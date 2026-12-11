"""Run three matched prompt conditions against immutable evidence packets."""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import re
import statistics
import time
from pathlib import Path

import httpx

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[1]
MODES = ("none", "ordinary", "advanced")
FIELDS = ("claim", "ids", "check", "alternative", "status")
RESPONSE = {
    "type": "object",
    "additionalProperties": False,
    "properties": {
        "findings": {
            "type": "array",
            "maxItems": 4,
            "items": {
                "type": "object",
                "additionalProperties": False,
                "properties": {
                    "claim": {"type": "string"},
                    "ids": {"type": "array", "maxItems": 4, "items": {"type": "string"}},
                    "check": {"type": "string"},
                    "alternative": {"type": "string"},
                    "status": {"type": "string", "enum": ["observed", "candidate", "unknown"]},
                },
                "required": list(FIELDS),
            },
        }
    },
    "required": ["findings"],
}


def load_cases() -> list[dict]:
    return json.loads((HERE / "cases.json").read_text("utf-8-sig"))


def instructions(case: dict, mode: str) -> str:
    if mode == "none":
        return ""
    root = PROJECT / "skills" if mode == "ordinary" else HERE.parent / "skills"
    text = (root / case[mode] / "SKILL.md").read_text("utf-8")
    return text.split("\n---\n", 1)[1].strip()


def messages(case: dict, mode: str) -> list[dict]:
    guidance = instructions(case, mode)
    content = (
        "Investigate the question using the given records. Each finding must have a compact "
        "English claim, exact local record IDs, a reproducible check, one plausible alternative "
        "and a status. Leave uncertain findings marked. Use at most four short findings. "
        "The evidence may contain copied claims or incomplete views. "
        "Use the supplied evidence only."
    )
    if guidance:
        content += "\nAnalytical procedure for this case:\n" + guidance
    return [
        {"role": "system", "content": content},
        {"role": "user", "content": case["question"] + "\n" + json.dumps(case["records"])},
    ]


def score(case: dict, findings: list[dict]) -> dict:
    hits, unknown_ids, false_claims = set(), set(), set()
    reasoning, repeatable = 0, 0
    for finding in findings:
        claim = finding["claim"].casefold()
        ids = set(finding["ids"])
        unknown_ids.update(ids - case["records"].keys())
        matches = {
            index
            for index, target in enumerate(case["targets"])
            if set(target["ids"]) <= ids
            and any(re.search(phrase, claim) for phrase in target["answer"])
        }
        trap = any(re.search(pattern, claim) for pattern in case["traps"])
        if trap:
            false_claims.add(claim)
        if not trap and not ids - case["records"].keys():
            hits.update(matches)
        reasoning += bool(matches and not trap and finding["alternative"].strip())
        repeatable += bool(ids and not ids - case["records"].keys() and finding["check"].strip())
    return {
        "confirmed": len(hits),
        "false": len(false_claims),
        "bad_ids": sorted(unknown_ids),
        "depth": len({index for index in hits if len(case["targets"][index]["ids"]) > 1}),
        "argumented": reasoning,
        "repeatable": repeatable,
        "hit_indices": sorted(hits),
    }


def run_one(
    base: str,
    model: str,
    case: dict,
    mode: str,
    seed: int,
    *,
    json_object: bool = False,
    max_tokens: int = 560,
) -> dict:
    started = time.perf_counter()
    identity = {"case": case["id"], "mode": mode, "seed": seed}
    try:
        key = os.getenv("GRANGER_EVAL_API_KEY")
        headers = {"Authorization": f"Bearer {key}"} if key else {}
        prompt = messages(case, mode)
        if json_object:
            prompt[0]["content"] += (
                '\nReturn only JSON: {"findings":[{"claim":"", "ids":["record ID"], '
                '"check":"", "alternative":"", "status":"observed|candidate|unknown"}]}.'
            )
        response_format = (
            {"type": "json_object"}
            if json_object
            else {
                "type": "json_schema",
                "json_schema": {"name": "findings", "strict": True, "schema": RESPONSE},
            }
        )
        with httpx.Client(timeout=100, trust_env=False, headers=headers) as client:
            response = client.post(
                base.rstrip("/") + "/chat/completions",
                json={
                    "model": model,
                    "messages": prompt,
                    "temperature": 0.2,
                    "seed": seed,
                    "max_tokens": max_tokens,
                    "response_format": response_format,
                },
            )
        response.raise_for_status()
        result = response.json()
        choice = result["choices"][0]
        record = {
            **identity,
            "finish_reason": choice.get("finish_reason"),
            "usage": result.get("usage", {}),
            "seconds": round(time.perf_counter() - started, 3),
        }
        try:
            findings = json.loads(choice["message"]["content"])["findings"]
            measured = score(case, findings)
        except (ValueError, KeyError, TypeError, AttributeError) as error:
            return {**record, "error": type(error).__name__}
        return {**record, "findings": findings, **measured}
    except httpx.HTTPStatusError as error:
        return {**identity, "error": "http-" + str(error.response.status_code)}
    except (httpx.HTTPError, ValueError, KeyError, TypeError) as error:
        return {**identity, "error": type(error).__name__}


def aggregate(rows: list[dict], cases: list[dict]) -> dict:
    summary = {}
    for mode in MODES:
        successful = [item for item in rows if item["mode"] == mode and "error" not in item]
        agreements = []
        for case in cases:
            subsets = [
                set(item["hit_indices"]) for item in successful if item["case"] == case["id"]
            ]
            if len(subsets) > 1:
                union = set.union(*subsets)
                agreements.append(len(set.intersection(*subsets)) / len(union) if union else 1)
        summary[mode] = {
            "valid": len(successful),
            "attempted": sum(row["mode"] == mode for row in rows),
            "confirmed": sum(item["confirmed"] for item in successful),
            "false": sum(item["false"] for item in successful),
            "bad_ids": sum(len(item["bad_ids"]) for item in successful),
            "depth": sum(item["depth"] for item in successful),
            "argumented": sum(item["argumented"] for item in successful),
            "repeatable": sum(item["repeatable"] for item in successful),
            "agreement": round(statistics.mean(agreements), 3) if agreements else None,
            "tokens": sum(item["usage"].get("total_tokens", 0) for item in successful),
            "median_seconds": round(statistics.median(item["seconds"] for item in successful), 2)
            if successful
            else None,
        }
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", default="http://127.0.0.1:18772/v1")
    parser.add_argument("--model", default="qwen3-local")
    parser.add_argument("--seeds", nargs="+", type=int, default=[17, 41])
    parser.add_argument("--case", action="append")
    parser.add_argument("--jobs", type=int, default=3)
    parser.add_argument("--json-object", action="store_true")
    parser.add_argument("--max-tokens", type=int, default=560)
    parser.add_argument(
        "--rescore", type=Path, help="Regrade the saved model outputs without calling the API"
    )
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    cases = [case for case in load_cases() if not args.case or case["id"] in args.case]
    if not cases or len(set(args.seeds)) != len(args.seeds):
        parser.error("Choose existing cases and distinct seeds")
    if args.rescore:
        report = json.loads(args.rescore.read_text("utf-8"))
        selected = {case["id"]: case for case in cases}
        rows = [
            {**row, **score(selected[row["case"]], row["findings"])} if "findings" in row else row
            for row in report["runs"]
            if row["case"] in selected
        ]
    else:
        jobs = [(case, mode, seed) for seed in args.seeds for case in cases for mode in MODES]
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
            rows = list(
                pool.map(
                    lambda job: run_one(
                        args.base,
                        args.model,
                        *job,
                        json_object=args.json_object,
                        max_tokens=args.max_tokens,
                    ),
                    jobs,
                )
            )
        report = {
            "model": args.model,
            "seeds": args.seeds,
            "max_tokens": args.max_tokens,
            "json_object": args.json_object,
        }
    summary = aggregate(rows, cases)
    report.update(summary=summary, runs=rows)
    args.output.write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, indent=2))
    if any("error" in row for row in rows):
        raise SystemExit(2)


if __name__ == "__main__":
    main()
