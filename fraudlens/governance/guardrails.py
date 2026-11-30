"""Output guardrails run on every case file (and every customer-facing draft) before it can reach a human.

Checks:
  * citation enforcement - every claim must cite >=1 evidence id that exists; every narrative sentence must
    carry an [E-xx] citation; no evidence id may be invented.
  * false promises - the agent must never promise outcomes ("you will get a refund", "guaranteed").
  * vulnerability signals - cardholder text mentioning bereavement, illness, hardship, coercion etc. forces a
    vulnerable-customer flag and human handling (in the spirit of the FCA's Consumer Duty guidance).
  * policy consistency - deterministic rules the model cannot override (e.g. cannot close a case whose
    calibrated fraud probability is above the escalation threshold).
  * PII leakage - no raw PAN/email/phone may appear in model-written text.
"""

from __future__ import annotations

import re

CITE_RE = re.compile("\\[(E-\\d{2,3})\\]")
FALSE_PROMISE = [
    "\\b(you|the customer|cardholder)\\s+will\\s+(definitely\\s+|certainly\\s+)?(get|receive|be\\s+refunded|be\\s+reimbursed)",
    "\\bguarantee(d|s)?\\b",
    "\\bwe\\s+will\\s+(refund|reimburse|credit)\\b",
    "\\b100\\s?%\\s+(certain|sure)\\b",
    "\\bno\\s+risk\\b",
    "\\bdefinitely\\s+(win|succeed)\\b",
]
VULNERABILITY = {
    "bereavement": "\\b(passed away|died|death|bereave\\w*|funeral)\\b",
    "health": "\\b(hospital|illness|cancer|dementia|disabled|disability|mental health|depress\\w*|anxiety)\\b",
    "financial_hardship": "\\b(can'?t afford|cannot afford|debt|bailiff|evict\\w*|benefits|struggling|rent arrears)\\b",
    "coercion_or_scam": "\\b(threaten\\w*|pressured|told me to|scam\\w*|romance|police called|safe account)\\b",
    "capability": "\\b(confused|don'?t understand|elderly|my (mum|dad|mother|father) (uses|used))\\b",
    "self_harm": "\\b(suicid\\w*|end it all|self[- ]harm)\\b",
}


def _sentences(text: str) -> list[str]:
    raise NotImplementedError("Implementation not included in the public scaffold.")


def check_citations(case: dict, evidence_ids: set[str]) -> list[str]:
    raise NotImplementedError("Implementation not included in the public scaffold.")


def check_false_promises(*texts: str) -> list[str]:
    raise NotImplementedError("Implementation not included in the public scaffold.")


def vulnerability_signals(text: str) -> list[str]:
    raise NotImplementedError("Implementation not included in the public scaffold.")


def pii_leaks(*texts: str) -> list[str]:
    raise NotImplementedError("Implementation not included in the public scaffold.")


def policy_check(case: dict, ctx: dict) -> list[dict]:
    """Deterministic overrides. Returns a list of {rule, from, to, reason}."""
    raise NotImplementedError("Implementation not included in the public scaffold.")


def run_all(case: dict, evidence_ids: set[str], ctx: dict) -> dict:
    raise NotImplementedError("Implementation not included in the public scaffold.")
