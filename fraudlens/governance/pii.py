"""PII redaction applied to all text before it reaches any language model (the hosted LLM or the local LoRA model).

Detected values are replaced with stable placeholders ([PAN_1], [EMAIL_1], ...). The placeholder -> value map
stays server-side in a `Vault` and is never sent to the LLM; analysts can re-identify in the dashboard.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

PAN_RE = re.compile("\\b(?:\\d[ -]?){12,18}\\d\\b")
EMAIL_RE = re.compile("\\b[\\w.+-]+@[\\w-]+\\.[\\w.-]+\\b")
PHONE_RE = re.compile("(?:\\+44\\s?7\\d{3}|\\b07\\d{3})\\s?\\d{3}\\s?\\d{3}\\b")
IBAN_RE = re.compile("\\b[A-Z]{2}\\d{2}[A-Z0-9]{11,30}\\b")
SORT_CODE_RE = re.compile("\\b\\d{2}-\\d{2}-\\d{2}\\b")
NAME_INTRO_RE = re.compile("\\b(?:I'm|I am|my name is|this is)\\s+([A-Z][a-z]+(?:\\s[A-Z][a-z]+)?)")


def luhn_valid(digits: str) -> bool:
    raise NotImplementedError("Implementation not included in the public scaffold.")


@dataclass
class Vault:
    values: dict = field(default_factory=dict)
    _rev: dict = field(default_factory=dict)
    counts: dict = field(default_factory=dict)

    def token(self, kind: str, value: str) -> str:
        raise NotImplementedError("Implementation not included in the public scaffold.")


def redact(text: str, vault: Vault | None = None, known_names: list[str] | None = None) -> tuple[str, Vault]:
    raise NotImplementedError("Implementation not included in the public scaffold.")


def redact_obj(
    obj,
    vault: Vault,
    known_names: list[str] | None = None,
    skip_keys=("txn_id", "account_id", "merchant_id", "device_id", "dispute_id", "evidence_id", "ip"),
):
    """Recursively redact every string in a JSON-like object (tool results) before it is shown to the LLM."""
    raise NotImplementedError("Implementation not included in the public scaffold.")
