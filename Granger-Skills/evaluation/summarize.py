"""Summarize blind grades, deterministic checks and provider usage."""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path
from statistics import mean, median

from compare import cases_for
from review import load_reports
from run import score


def row_key(row: dict) -> tuple:
    return row["model"], row["suite"], row["case"], row["mode"], row["seed"]


def read_grades(paths: list[Path]) -> dict:
    grades = {}
    for path in paths:
        for line in path.read_text("utf-8").splitlines():
            item = json.loads(line)
            for grade in item["grades"]:
                key = row_key({"suite": item["suite"], "case": item["case"], **grade})
                if key in grades:
                    raise ValueError(f"duplicate grade {key}")
                grades[key] = grade
    return grades


def grouped_scores(rows: list[dict], grades: dict) -> dict:
    cases = {
        (suite, case["id"]): case
        for suite in {r["suite"] for r in rows}
        for case in cases_for(suite)
    }
    grouped = defaultdict(list)
    for row in rows:
        grouped[(row["model"], row["suite"], row["mode"])].append(row)
    summary = defaultdict(dict)
    for (model, suite, mode), attempts in sorted(grouped.items()):
        selected = defaultdict(list)
        tokens = defaultdict(int)
        falses = unsupported = duplicates = confirmations = bad_ids = goal_ceiling = 0
        calls = good_calls = graded = completed = known_traps = legacy_hits = 0
        for row in attempts:
            case = cases[(suite, row["case"])]
            goal_ceiling += len(case["targets"])
            key = row_key(row)
            for item, amount in row["usage"].items():
                tokens[item] += amount
            for turn in row["turns"]:
                results = turn.get("tool_results", [])
                calls += len(results)
                good_calls += sum("error" not in result for result in results)
            if "findings" in row:
                completed += 1
                bad_ids += len(
                    {identifier for finding in row["findings"] for identifier in finding["ids"]}
                    - case["records"].keys()
                )
                legacy = score(case, row["findings"])
                known_traps += legacy["false"]
                legacy_hits += legacy["confirmed"]
            if grade := grades.get(key):
                graded += 1
                hits = set(grade["hits"])
                confirmations += len(hits)
                falses += len(grade["false"])
                unsupported += len(grade["unsupported"])
                duplicates += grade["duplicates"]
                selected[case["id"]].append(hits)
        agreements = []
        for sets in selected.values():
            if len(sets) > 1:
                union = set.union(*sets)
                agreements.append(len(set.intersection(*sets)) / len(union) if union else 1)
        summary[f"{model}/{suite}"][mode] = {
            "attempts": len(attempts),
            "completed": completed,
            "grades": graded,
            "confirmed": confirmations if graded else None,
            "goal_ceiling": goal_ceiling,
            "false": falses if graded else None,
            "unsupported": unsupported if graded else None,
            "duplicates": duplicates if graded else None,
            "bad_ids": bad_ids,
            "known_traps": known_traps,
            "legacy_hits": legacy_hits,
            "agreement": round(mean(agreements), 3) if agreements else None,
            "tokens": dict(tokens),
            "median_seconds": round(median(r["seconds"] for r in attempts), 2),
            "calls": calls,
            "successful_calls": good_calls,
        }
    return dict(summary)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, nargs="+", required=True)
    parser.add_argument("--grades", type=Path, nargs="+", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    rows = load_reports(args.input)
    if len({row_key(row) for row in rows}) != len(rows):
        raise ValueError("duplicate benchmark row")
    grades = read_grades(args.grades)
    summary = grouped_scores(rows, grades)
    comparison = grouped_scores(
        [row for row in rows if row["suite"] == "original" and row["seed"] in (17, 41)], grades
    )
    document = {"all_seeds": summary, "original_seeds_17_41": comparison}
    args.output.write_text(
        json.dumps(document, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(
        json.dumps(
            {
                key: {
                    mode: (r["completed"], r["confirmed"], r["tokens"].get("total_tokens"))
                    for mode, r in rows.items()
                }
                for key, rows in summary.items()
            }
        )
    )


if __name__ == "__main__":
    main()
