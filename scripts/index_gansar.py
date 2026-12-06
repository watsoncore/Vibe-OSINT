"""Index public entry points from a checked-out Gansar source tree."""

import argparse
import ast
import json
import subprocess
from collections import Counter
from pathlib import Path


def describe(call: ast.FunctionDef | ast.AsyncFunctionDef) -> dict:
    arguments = call.args
    names = [arg.arg for arg in [*arguments.posonlyargs, *arguments.args, *arguments.kwonlyargs]]
    for modifier, item in (("*", arguments.vararg), ("**", arguments.kwarg)):
        if item:
            names.append(modifier + item.arg)
    return {
        "name": call.name,
        "line": call.lineno,
        "async": isinstance(call, ast.AsyncFunctionDef),
        "parameters": names,
        "returns": ast.unparse(call.returns) if call.returns else None,
    }


def index(root: Path) -> dict:
    def git(*args: str) -> str:
        return subprocess.check_output(["git", "-C", str(root), *args], encoding="utf-8").strip()

    files = git("ls-files", "app").splitlines()
    modules = []
    for name in files:
        path = root / name
        if path.suffix != ".py":
            continue
        tree = ast.parse(path.read_text(encoding="utf-8-sig"), filename=name)
        functions = []
        classes = []
        for node in tree.body:
            if not isinstance(node, ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef):
                continue
            if node.name.startswith("_"):
                continue
            if isinstance(node, ast.ClassDef):
                methods = [
                    describe(item)
                    for item in node.body
                    if isinstance(item, ast.FunctionDef | ast.AsyncFunctionDef)
                    and (not item.name.startswith("_") or item.name == "__init__")
                ]
                classes.append(
                    {
                        "name": node.name,
                        "line": node.lineno,
                        "methods": methods,
                        "fields": [
                            item.target.id
                            for item in node.body
                            if isinstance(item, ast.AnnAssign)
                            and isinstance(item.target, ast.Name)
                            and not item.target.id.startswith("_")
                        ],
                    }
                )
            else:
                functions.append(describe(node))
        modules.append({"path": name, "classes": classes, "functions": functions})
    return {
        "revision": git("rev-parse", "HEAD"),
        "tracked_app_files_by_area": dict(
            sorted(
                Counter(
                    name.split("/")[1] if name.count("/") > 1 else "(app root)" for name in files
                ).items()
            )
        ),
        "modules": modules,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("gansar", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.write_text(json.dumps(index(args.gansar), indent=2) + "\n", encoding="utf-8")
