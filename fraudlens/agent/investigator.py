"""The FraudLens investigator agent.

Flow (both transaction alerts and card disputes):
    intake -> score (PyTorch model) -> plan -> gather evidence (tools) -> decide (close / escalate / SAR, or
    file / decline chargeback) with confidence -> cited case file (JSON + narrative) -> chargeback draft for
    disputes -> guardrails + deterministic policy -> PENDING human approval.

Two planners share the same tools, evidence store, redaction, audit log and guardrails:
  * "llm"     - a frontier LLM (manual tool-use loop) plans, calls tools and submits the case file.
  * "offline" - a deterministic rule-based planner, used when no API key is set (and in tests / CI).

Nothing the agent decides is executed. Every case ends in `pending_approval`; only a named human can approve it.
"""

from __future__ import annotations

import os

from fraudlens.agent.tools import ToolBox
from fraudlens.governance.audit import AuditLog

MODEL = os.getenv("FRAUDLENS_LLM_MODEL", "")
MAX_TURNS = 14
DECISIONS_TXN = ["close", "escalate", "sar"]
DECISIONS_DISPUTE = ["file_chargeback", "decline_chargeback", "escalate"]
SYSTEM_PROMPT = ""
SUBMIT_TOOL = dict(
    name="submit_case_file",
    description="Submit the final case file. Call this exactly once, after gathering evidence.",
    strict=True,
    input_schema={
        "type": "object",
        "additionalProperties": False,
        "required": ["plan", "decision", "confidence", "claims", "narrative", "chargeback_summary"],
        "properties": {
            "plan": {
                "type": "array",
                "items": {"type": "string"},
                "description": "The investigation steps you took.",
            },
            "decision": {"type": "string", "enum": DECISIONS_TXN + DECISIONS_DISPUTE[:2]},
            "confidence": {
                "type": "number",
                "description": "Probability (0-1) that the decision is correct.",
            },
            "claims": {
                "type": "array",
                "items": {
                    "type": "object",
                    "additionalProperties": False,
                    "required": ["text", "evidence_ids"],
                    "properties": {
                        "text": {"type": "string"},
                        "evidence_ids": {"type": "array", "items": {"type": "string"}},
                    },
                },
            },
            "narrative": {
                "type": "string",
                "description": "4-8 sentence case narrative; every sentence cites evidence ids.",
            },
            "chargeback_summary": {
                "type": "string",
                "description": "For disputes with decision file_chargeback: the summary to send with the chargeback. Otherwise an empty string.",
            },
        },
    },
)


def _clean(o):
    """JSON-safe copy: NaN/inf -> None, numpy scalars -> Python."""
    raise NotImplementedError("Implementation not included in the public scaffold.")


class CaseContext:
    def __init__(self, kind: str, subject: str, audit: AuditLog, known_names: list[str]):
        raise NotImplementedError("Implementation not included in the public scaffold.")

    def add(self, tool: str, args: dict, result: dict, actor: str) -> dict:
        raise NotImplementedError("Implementation not included in the public scaffold.")

    @property
    def ids(self) -> set[str]:
        raise NotImplementedError("Implementation not included in the public scaffold.")

    def get(self, tool: str) -> dict | None:
        raise NotImplementedError("Implementation not included in the public scaffold.")


class Investigator:
    def __init__(
        self, toolbox: ToolBox | None = None, audit: AuditLog | None = None, mode: str | None = None
    ):
        raise NotImplementedError("Implementation not included in the public scaffold.")

    def investigate_transaction(self, txn_id: str) -> dict:
        raise NotImplementedError("Implementation not included in the public scaffold.")

    def investigate_dispute(self, dispute_id: str) -> dict:
        raise NotImplementedError("Implementation not included in the public scaffold.")

    def _run_planner(self, ctx: CaseContext) -> dict:
        raise NotImplementedError("Implementation not included in the public scaffold.")

    def _vulnerability(self, ctx) -> list[str]:
        raise NotImplementedError("Implementation not included in the public scaffold.")

    def _policy_ctx(self, ctx) -> dict:
        raise NotImplementedError("Implementation not included in the public scaffold.")

    def _llm(self, ctx: CaseContext) -> dict:
        raise NotImplementedError("Implementation not included in the public scaffold.")

    def _offline(self, ctx: CaseContext) -> dict:
        raise NotImplementedError("Implementation not included in the public scaffold.")

    def _finish(self, ctx: CaseContext, sub: dict) -> dict:
        raise NotImplementedError("Implementation not included in the public scaffold.")

    def _chargeback(self, ctx: CaseContext, sub: dict, decision: str) -> dict | None:
        raise NotImplementedError("Implementation not included in the public scaffold.")


def record_decision(
    case_id: str, analyst: str, approve: bool, note: str = "", audit: AuditLog | None = None
) -> dict:
    """Human approval gate. The only path by which a case leaves `pending_approval`."""
    raise NotImplementedError("Implementation not included in the public scaffold.")
