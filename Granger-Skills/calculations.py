"""Bounded deterministic calculations for Granger-Skills and its read-only MCP."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime
from decimal import Decimal, localcontext
from statistics import median

MAX_INPUT = 24_000
MAX_ROWS = 100
IDENTITY = re.compile(r"[A-Za-z0-9._:/-]{1,120}")
INTEGER = re.compile(r"[+-]?[0-9]{1,160}")
DECIMAL = re.compile(r"[+-]?[0-9]{1,160}(?:\.[0-9]{1,80})?")


def integer(value: object) -> int:
    if isinstance(value, str) and INTEGER.fullmatch(value):
        return int(value)
    raise ValueError("integer operands must be decimal strings")


def decimal(value: object) -> Decimal:
    if isinstance(value, str) and DECIMAL.fullmatch(value):
        return Decimal(value)
    raise ValueError("decimal operands must be strings without exponents")


def difference(values: dict, *, fractional: bool = False) -> dict:
    if fractional:
        a, b = decimal(values["left"]), decimal(values["right"])
        with localcontext() as context:
            context.prec = 256
            result = b - a
        return {"right_minus_left": format(result, "f"), "equal": a == b}
    a, b = integer(values["left"]), integer(values["right"])
    return {"right_minus_left": str(b - a), "equal": a == b}


def bounds(values: dict) -> dict:
    lower = upper = integer(values["observed"])
    for item in rows(values["intervals"]):
        low, high = map(integer, (item["low"], item["high"]))
        if low > high:
            raise ValueError("invalid interval")
        lower += low
        upper += high
    return {"minimum": str(lower), "maximum": str(upper)}


def rows(value: object) -> list:
    if isinstance(value, list) and len(value) <= MAX_ROWS:
        return value
    raise ValueError(f"expected a list with up to {MAX_ROWS} entries")


def identity(value: object) -> str:
    if isinstance(value, str) and IDENTITY.fullmatch(value):
        return value
    raise ValueError("invalid identifier")


def duplicates(values: dict) -> dict:
    groups = defaultdict(list)
    seen = set()
    for item in rows(values["rows"]):
        identifier = identity(item["id"])
        if identifier in seen:
            raise ValueError("observation IDs must be unique")
        seen.add(identifier)
        key = tuple(identity(item[field]) for field in ("namespace", "key", "version"))
        groups[key].append(identifier)
    return {
        "repeated_keys": [
            {"key": list(key), "ids": ids} for key, ids in groups.items() if len(ids) > 1
        ],
        "groups": len(groups),
    }


def _time(value: object) -> int | datetime:
    if isinstance(value, str) and INTEGER.fullmatch(value):
        return integer(value)
    if not isinstance(value, str):
        raise TypeError("use an integer string or a timezone-aware ISO timestamp")
    parsed = datetime.fromisoformat(value)
    if parsed.utcoffset() is None:
        raise ValueError("timestamps must have a timezone")
    return parsed


def temporal_paths(values: dict) -> dict:
    start = identity(values["start"])
    target = identity(values["target"]) if values.get("target") is not None else None
    layer = identity(values["layer"])
    edges = defaultdict(list)
    seen = set()
    clocks = set()
    excluded = []
    for item in rows(values["edges"]):
        identifier = identity(item["id"])
        if identifier in seen:
            raise ValueError("edge IDs must be unique")
        seen.add(identifier)
        if item["status"] != "observed" or item["layer"] != layer:
            excluded.append(identifier)
            continue
        clock = _time(item["time"])
        clocks.add(type(clock))
        edges[identity(item["from"])].append((clock, identifier, identity(item["to"])))
    if len(clocks) > 1:
        raise ValueError("use the same time basis for every edge")
    stack = [(start, None, [start], [])]
    found = []
    visited = 0
    truncated = False
    while stack:
        node, previous, vertices, path = stack.pop()
        visited += 1
        if len(found) == 40 or visited > 2500:
            truncated = True
            break
        if path and (target is None or node == target):
            found.append({"nodes": vertices, "ids": path})
        if path and (node == start or node == target):
            continue
        for time, identifier, end in sorted(edges[node], reverse=True):
            if (previous is None or time > previous) and (end == start or end not in vertices):
                if len(path) == 6:
                    truncated = True
                else:
                    stack.append((end, time, [*vertices, end], [*path, identifier]))
    return {"paths": found, "ignored_edges": excluded, "truncated": truncated}


def graph_degrees(values: dict) -> dict:
    ins, outs = Counter(), Counter()
    seen = set()
    for edge in rows(values["edges"]):
        identifier = identity(edge["id"])
        if identifier in seen:
            raise ValueError("edge IDs must be unique")
        seen.add(identifier)
        if edge["status"] == "observed" and edge["layer"] == values["layer"]:
            outs[identity(edge["from"])] += 1
            ins[identity(edge["to"])] += 1
    return {
        "degree": {
            node: {"in": ins[node], "out": outs[node]} for node in sorted(ins.keys() | outs.keys())
        }
    }


def _exact_median(values: list[Decimal]) -> Decimal:
    with localcontext() as context:
        context.prec = 256
        return median(values)


def robust_summary(values: dict) -> dict:
    data = [decimal(value) for value in rows(values["values"])]
    if not data:
        raise ValueError("median needs at least one observation")
    center = _exact_median(data)
    with localcontext() as context:
        context.prec = 256
        deviation = _exact_median([abs(value - center) for value in data])
    return {"n": len(data), "median": format(center, "f"), "mad": format(deviation, "f")}


def evidence_ids(values: dict) -> dict:
    known = {identity(value) for value in rows(values["known"])}
    requested = [identity(value) for value in rows(values["requested"])]
    counts = Counter(requested)
    return {
        "known": sorted(known.intersection(requested)),
        "unknown": sorted(counts.keys() - known),
        "repeated": sorted(key for key, count in counts.items() if count > 1),
    }


OPERATIONS = {
    "integer_difference": difference,
    "decimal_difference": lambda values: difference(values, fractional=True),
    "integer_bounds": bounds,
    "duplicates": duplicates,
    "temporal_paths": temporal_paths,
    "graph_degrees": graph_degrees,
    "robust_summary": robust_summary,
    "evidence_ids": evidence_ids,
}


def calculate(operation: str, records_json: str) -> dict:
    if operation not in OPERATIONS or len(records_json) > MAX_INPUT:
        raise ValueError("unknown operation or oversized input")
    try:
        values = json.loads(records_json)
        if not isinstance(values, dict):
            raise TypeError("expected a JSON object")
        return OPERATIONS[operation](values)
    except (KeyError, TypeError, RecursionError):
        raise ValueError("invalid calculation inputs") from None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=OPERATIONS)
    args = parser.parse_args()
    print(json.dumps(calculate(args.operation, sys.stdin.read(MAX_INPUT + 1)), ensure_ascii=False))


if __name__ == "__main__":
    main()
