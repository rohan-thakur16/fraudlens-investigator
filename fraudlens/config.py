"""Central paths and run-scale settings. Scale is chosen with FRAUDLENS_SCALE=small|full."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "generated"
ARTIFACTS = ROOT / "artifacts"
CASES_DIR = ARTIFACTS / "cases"
AUDIT_LOG = ARTIFACTS / "audit" / "audit.jsonl"
REPORTS = ROOT / "reports"


@dataclass(frozen=True)
class Scale:
    name: str
    n_accounts: int
    n_merchants: int
    days: int
    n_disputes: int
    llm_name: str
    llm_train_examples: int
    llm_epochs: int
    mlp_epochs: int


SCALES = {
    "tiny": Scale("tiny", 400, 60, 10, 120, "Qwen/Qwen2.5-0.5B-Instruct", 60, 1, 2),
    "small": Scale("small", 4000, 300, 30, 1200, "Qwen/Qwen2.5-0.5B-Instruct", 600, 2, 12),
    "full": Scale("full", 40000, 1500, 60, 6000, "Qwen/Qwen2.5-1.5B-Instruct", 4000, 3, 25),
}


def get_scale(name: str | None = None) -> Scale:
    raise NotImplementedError("Implementation not included in the public scaffold.")


SEED = 7
