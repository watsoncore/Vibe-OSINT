"""Run the same evidence and real deterministic tools under four prompt conditions."""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import random
import re
import runpy
import time
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile

import httpx
from pydantic import BaseModel, ConfigDict, Field
from run import HERE, PROJECT, load_cases

PACK = HERE.parent
calculate = runpy.run_path(str(PACK / "calculations.py"))["calculate"]
MODES = ("none", "ordinary", "v1.0", "v1.1")
SYSTEM = (
    "Analyze the question and supplied records. Return JSON only with findings. "
    "Each finding has claim (concise English), ids (exact source IDs), check (test or calculation), "
    "alternative (material alternative or empty), status (observed, candidate or unknown). "
    "Return at most 5 findings. An empty list is fine. Use the calculation tool for exact "
    "arithmetic, chronological paths or other supported calculations. Do not invent records. "
    'Example of shape: {"findings":[{"claim":"","ids":[],"check":"","alternative":"","status":"unknown"}]}'
)
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "calculate_public_analysis",
            "description": (
                "Deterministic. integer_difference or decimal_difference: {left,right} decimal strings, result right-left. "
                "integer_bounds: {observed,intervals:[{low,high}]}, all integer strings. "
                "temporal_paths: {start,target?,layer,edges:[{id,from,to,time,status,layer}]}, time is an integer string "
                "or zoned ISO and only observed same-layer edges count. "
                "duplicates: {rows:[{id,namespace,key,version}]}. "
                "robust_summary: {values:[decimal strings]}. evidence_ids: {known,requested} arrays. "
                "Pass actual observed values, do not insert guessed values."
            ),
            "parameters": {
                "type": "object",
                "properties": {"operation": {"type": "string"}, "records_json": {"type": "string"}},
                "required": ["operation", "records_json"],
                "additionalProperties": False,
            },
        },
    }
]


class Finding(BaseModel):
    model_config = ConfigDict(extra="ignore")
    claim: str
    ids: list[str] = Field(max_length=25)
    check: str = ""
    alternative: str = ""
    status: str = "unknown"


class Reply(BaseModel):
    model_config = ConfigDict(extra="ignore")
    findings: list[Finding] = Field(max_length=5)


def cases_for(suite: str) -> list[dict]:
    if suite == "original":
        return load_cases()
    path = HERE / ("holdout.json" if suite == "holdout" else "hard-cases.json")
    return json.loads(path.read_text("utf-8-sig"))


def body(text: str) -> str:
    return text.replace("\r\n", "\n").split("\n---\n", 1)[1].strip()


def guidance(case: dict, mode: str) -> str:
    if mode == "none":
        return ""
    if mode == "hard":
        return (PACK / "Hard-Prompts" / (case["prompt"] + ".md")).read_text("utf-8-sig").strip()
    if mode == "ordinary":
        return body((PROJECT / "skills" / case["ordinary"] / "SKILL.md").read_text("utf-8"))
    path = "skills/" + case["advanced"] + "/SKILL.md"
    if mode == "v1.0":
        with ZipFile(HERE / "skills-v1.0.zip") as archive:
            return body(archive.read(path).decode("utf-8-sig"))
    return body((PACK / path).read_text("utf-8"))


def dispatch(call: dict) -> dict:
    try:
        function = call["function"]
        if function["name"] != "calculate_public_analysis":
            return {"error": "unknown tool"}
        args = json.loads(function["arguments"])
        return calculate(args["operation"], args["records_json"])
    except (ValueError, KeyError, TypeError):
        return {"error": "invalid calculation arguments"}


def parse(content: str) -> list[dict]:
    # Keep recoverable findings even when a server adds commentary or ancillary fields.
    fenced = re.findall(r"```(?:json)?\s*(.*?)\s*```", content, re.DOTALL)
    if len(fenced) > 1:
        raise ValueError("ambiguous response")
    candidate = fenced[0] if fenced else content.strip()
    try:
        return Reply.model_validate_json(candidate).model_dump()["findings"]
    except ValueError:
        prefix = re.match(r'^\s*\{\s*"findings"\s*:\s*', candidate)
        if not prefix:
            raise
        findings, _ = json.JSONDecoder().raw_decode(candidate[prefix.end() :])
        return Reply.model_validate({"findings": findings}).model_dump()["findings"]


def run_trial(
    client: httpx.Client,
    model: str,
    case: dict,
    mode: str,
    seed: int,
    max_tokens: int,
    no_thinking: bool = False,
) -> dict:
    started = time.perf_counter()
    method = guidance(case, mode)
    system = SYSTEM + ("\n\nApplied investigation method:\n" + method if method else "")
    prompt = [
        {"role": "system", "content": system},
        {
            "role": "user",
            "content": case["question"] + "\n" + json.dumps(case["records"], ensure_ascii=False),
        },
    ]
    record = {
        "case": case["id"],
        "mode": mode,
        "seed": seed,
        "instruction_sha256": sha256(method.encode()).hexdigest(),
        "instruction_chars": len(method),
        "usage": {},
        "turns": [],
    }
    try:
        for index in range(4):
            request = {
                "model": model,
                "messages": prompt,
                "temperature": 0.2,
                "seed": seed,
                "max_tokens": max_tokens,
            }
            if no_thinking:
                request["chat_template_kwargs"] = {"enable_thinking": False}
            if index < 3:
                request["tools"] = TOOLS
                request["tool_choice"] = "auto"
            else:
                request["response_format"] = {"type": "json_object"}
            response = client.post("chat/completions", json=request)
            response.raise_for_status()
            payload = response.json()
            choice = payload["choices"][0]
            message = choice["message"]
            usage = payload.get("usage", {})
            for key in ("prompt_tokens", "completion_tokens", "total_tokens"):
                if isinstance(value := usage.get(key), int):
                    record["usage"][key] = record["usage"].get(key, 0) + value
            turn = {"content": message.get("content"), "finish_reason": choice.get("finish_reason")}
            record["turns"].append(turn)
            if cont := message.get("tool_calls"):
                turn["tool_calls"] = cont
                prompt.append(message)
                outputs = [dispatch(call) for call in cont]
                turn["tool_results"] = outputs
                for call, result in zip(cont, outputs, strict=True):
                    prompt.append(
                        {"role": "tool", "tool_call_id": call["id"], "content": json.dumps(result)}
                    )
            else:
                record["findings"] = parse(message.get("content") or "")
                break
        if "findings" not in record:
            record["error"] = "no-final-answer"
    except httpx.HTTPStatusError as error:
        record["error"] = f"http-{error.response.status_code}"
    except (httpx.HTTPError, ValueError, TypeError, KeyError, IndexError) as error:
        record["error"] = type(error).__name__
    record["seconds"] = round(time.perf_counter() - started, 3)
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True)
    parser.add_argument("--model", required=True)
    parser.add_argument("--suite", choices=("original", "holdout", "hard"), default="original")
    parser.add_argument("--seeds", nargs="+", type=int, default=[17, 41, 73])
    parser.add_argument("--case", action="append")
    parser.add_argument("--modes", nargs="+", choices=(*MODES, "hard"))
    parser.add_argument("--jobs", type=int, default=3)
    parser.add_argument("--max-tokens", type=int, default=1500)
    parser.add_argument(
        "--no-thinking", action="store_true", help="Disable thinking in compatible local templates"
    )
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    modes = args.modes or (("none", "hard") if args.suite == "hard" else MODES)
    cases = [case for case in cases_for(args.suite) if not args.case or case["id"] in args.case]
    if not cases or len(set(args.seeds)) != len(args.seeds) or len(set(modes)) != len(modes):
        parser.error("Choose existing cases, distinct seeds and distinct modes")
    jobs = [(case, mode, seed) for case in cases for mode in modes for seed in args.seeds]
    random.Random(127).shuffle(jobs)
    secret = os.getenv("GRANGER_EVAL_API_KEY")
    headers = {"Authorization": f"Bearer {secret}"} if secret else {}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with (
        httpx.Client(
            base_url=args.base.rstrip("/") + "/", headers=headers, timeout=140, trust_env=False
        ) as client,
        concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool,
        args.output.open("x", encoding="utf-8") as file,
    ):
        for future in concurrent.futures.as_completed(
            [
                pool.submit(run_trial, client, args.model, *job, args.max_tokens, args.no_thinking)
                for job in jobs
            ]
        ):
            row = future.result()
            row.update(
                model=args.model,
                suite=args.suite,
                max_tokens=args.max_tokens,
                no_thinking=args.no_thinking,
            )
            file.write(json.dumps(row, ensure_ascii=False) + "\n")
            file.flush()
            print(row["case"], row["mode"], row["seed"], row.get("error", "ok"), flush=True)


if __name__ == "__main__":
    main()
