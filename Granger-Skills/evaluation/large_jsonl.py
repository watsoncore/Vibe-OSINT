"""Exercise the long-context method on a generated JSONL stream and SQLite index."""

from __future__ import annotations

import hashlib
import json
import sqlite3
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory

COUNT = 75_000
FIXTURE = [
    {"row_id": "early", "key": "same-event", "version": 1, "raw": "1000000000000000111"},
    {"row_id": "late", "key": "same-event", "version": 1, "raw": "1000000000000000111"},
    {"row_id": "revised", "key": "same-event", "version": 2, "raw": "1000000000000000114"},
    {"row_id": "unknown", "key": "unique-missing", "version": 1, "raw": None},
]


def run(root: Path) -> dict:
    filename = root / "synthetic.jsonl"
    digest = hashlib.sha256()
    special = {23: 0, COUNT - 3: 1, COUNT - 2: 2, COUNT - 1: 3}
    with filename.open("wb") as stream:
        for index in range(COUNT):
            row = (
                FIXTURE[special[index]]
                if index in special
                else {
                    "row_id": str(index),
                    "key": f"event-{index}",
                    "version": 1,
                    "raw": str(index),
                }
            )
            line = (json.dumps(row, separators=(",", ":")) + "\n").encode()
            stream.write(line)
            digest.update(line)
    with closing(sqlite3.connect(root / "index.sqlite")) as db, db:
        db.execute(
            "CREATE TABLE observations (line INTEGER PRIMARY KEY, key TEXT, version INTEGER, raw TEXT)"
        )
        with filename.open(encoding="utf-8") as stream:

            def records():
                for index, line in enumerate(stream, 1):
                    row = json.loads(line)
                    yield index, row["key"], row["version"], row["raw"]

            db.executemany("INSERT INTO observations VALUES (?, ?, ?, ?)", records())
        db.execute("CREATE INDEX event_idx ON observations (key, version)")
        repeats = db.execute(
            "SELECT key, version, raw, COUNT(*) FROM observations GROUP BY key, version, raw HAVING COUNT(*) > 1"
        ).fetchall()
        active = db.execute(
            "SELECT line, version, raw FROM observations WHERE key = 'same-event' ORDER BY line"
        ).fetchall()
        missing = db.execute("SELECT line FROM observations WHERE raw IS NULL").fetchone()[0]
    difference = int(active[-1][2]) - int(active[0][2])
    assert repeats == [("same-event", 1, "1000000000000000111", 2)]
    assert [row[0] for row in active] == [24, COUNT - 2, COUNT - 1]
    assert difference == 3 and missing == COUNT
    return {
        "rows": COUNT,
        "bytes": filename.stat().st_size,
        "sha256": digest.hexdigest(),
        "repeat_lines": [active[0][0], active[1][0]],
        "revision_line": active[-1][0],
        "exact_difference": str(difference),
        "null_line": missing,
    }


if __name__ == "__main__":
    with TemporaryDirectory(prefix="granger-long-context-") as directory:
        print(json.dumps(run(Path(directory)), indent=2))
