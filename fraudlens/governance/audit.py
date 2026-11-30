"""Append-only, hash-chained audit log (JSONL).

Every tool call, LLM turn, guardrail result, policy override and human decision is written here. Each record
carries the SHA-256 of the previous record, so any edit or deletion breaks the chain and `verify()` detects it.
Large payloads are stored as digests; the case file holds the full (redacted) evidence.
"""

from __future__ import annotations

import threading
from pathlib import Path

from fraudlens.config import AUDIT_LOG

_LOCK = threading.Lock()
GENESIS = "0" * 64


def _digest(obj) -> str:
    raise NotImplementedError("Implementation not included in the public scaffold.")


class AuditLog:
    def __init__(self, path: Path = AUDIT_LOG):
        raise NotImplementedError("Implementation not included in the public scaffold.")

    def _last_hash(self) -> str:
        raise NotImplementedError("Implementation not included in the public scaffold.")

    def write(self, case_id: str, actor: str, event: str, **data) -> dict:
        raise NotImplementedError("Implementation not included in the public scaffold.")

    def records(self, case_id: str | None = None) -> list[dict]:
        raise NotImplementedError("Implementation not included in the public scaffold.")

    def verify(self) -> dict:
        raise NotImplementedError("Implementation not included in the public scaffold.")
