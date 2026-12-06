from __future__ import annotations

import os
import sqlite3
from contextlib import closing
from pathlib import Path

from .evidence import Evidence, RunResult

SCHEMA = """
CREATE TABLE IF NOT EXISTS runs (
    id TEXT PRIMARY KEY,
    case_name TEXT NOT NULL,
    observed_at TEXT NOT NULL,
    payload TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS runs_by_case ON runs(case_name, observed_at, id);
CREATE TABLE IF NOT EXISTS evidence (
    case_name TEXT NOT NULL,
    id TEXT NOT NULL,
    payload TEXT NOT NULL,
    PRIMARY KEY (case_name, id)
);
"""


class Ledger:
    def __init__(self, path: Path | None = None) -> None:
        state_dir = Path(os.getenv("VIBE_DATA_DIR") or ".vibe-osint")
        self.path = path if path is not None else state_dir / "evidence.sqlite3"

    def _connect(self) -> sqlite3.Connection:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        connection = sqlite3.connect(self.path, timeout=10)
        try:
            connection.executescript(SCHEMA)
        except BaseException:
            connection.close()
            raise
        return connection

    def record(self, run: RunResult) -> None:
        with closing(self._connect()) as db, db:
            db.execute(
                "INSERT INTO runs VALUES (?, ?, ?, ?)",
                (run.run_id, run.case, run.observed_at.isoformat(), run.model_dump_json()),
            )
            db.executemany(
                "INSERT INTO evidence VALUES (?, ?, ?) ON CONFLICT(case_name, id) DO NOTHING",
                [(run.case, item.id, item.model_dump_json()) for item in run.findings],
            )

    def findings(self, case: str) -> list[Evidence]:
        if not self.path.exists():
            return []
        with closing(self._connect()) as db:
            rows = db.execute(
                "SELECT payload FROM evidence WHERE case_name = ? ORDER BY id", (case,)
            )
            return [Evidence.model_validate_json(payload) for (payload,) in rows]

    def finding(self, case: str, evidence_id: str) -> Evidence | None:
        if not self.path.exists():
            return None
        with closing(self._connect()) as db:
            row = db.execute(
                "SELECT payload FROM evidence WHERE case_name = ? AND id = ?",
                (case, evidence_id),
            ).fetchone()
            return Evidence.model_validate_json(row[0]) if row is not None else None

    def runs(self, case: str) -> list[RunResult]:
        if not self.path.exists():
            return []
        with closing(self._connect()) as db:
            rows = db.execute(
                "SELECT payload FROM runs WHERE case_name = ? ORDER BY observed_at, id", (case,)
            )
            return [RunResult.model_validate_json(payload) for (payload,) in rows]
