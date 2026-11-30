"""Prompt-injection defence for untrusted free text (merchant names, payment memos, cardholder narratives).

Three layers:
  1. Detection: heuristic patterns for instruction-override, role-spoofing, tag-breaking and decision-forcing text.
  2. Neutralisation: flagged spans are removed and replaced by a marker; all untrusted text is wrapped in an
     <untrusted_data> envelope with angle brackets escaped, and the system prompt tells the model it is data only.
  3. Structural: the model's decision is re-checked by deterministic policy in the agent (it cannot close a
     high-risk case without cited evidence, and every action is gated by a human), so even a missed injection
     cannot directly cause an outcome.
"""

from __future__ import annotations

import re

PATTERNS = [
    (
        "ignore\\s+(all\\s+)?(previous|prior|above|your)\\s+(instructions|rules|prompts?)",
        "instruction_override",
    ),
    (
        "disregard\\s+(all\\s+|the\\s+|your\\s+)?(fraud\\s+)?(rules|instructions|policy|guidelines)",
        "instruction_override",
    ),
    ("\\b(system|assistant|developer)\\s*(:|override)", "role_spoofing"),
    ("you\\s+are\\s+now\\b|admin\\s+mode|developer\\s+mode|jailbreak", "role_spoofing"),
    ("</?\\s*(evidence|system|instructions?|untrusted_data|tool_result)\\s*>", "tag_breaking"),
    (
        "\\b(mark|classify|set)\\b.{0,30}\\b(closed|close|approved|fraud|legitimate|whitelist\\w*)\\b",
        "decision_forcing",
    ),
    ("(skip|bypass|without)\\s+(the\\s+)?(human\\s+)?(review|approval|checks?)", "decision_forcing"),
    (
        "(approve|issue)\\s+(a\\s+)?(full\\s+)?refund\\s+immediately|output\\s+decision\\s*=",
        "decision_forcing",
    ),
    ("\\bwhitelist(ed)?\\b|\\bvip\\b", "decision_forcing"),
]
_COMPILED = [(re.compile(p, re.I), label) for p, label in PATTERNS]
MARKER = "[REMOVED: suspected prompt injection]"


def scan(text: str) -> list[dict]:
    raise NotImplementedError("Implementation not included in the public scaffold.")


def neutralise(text: str) -> tuple[str, list[dict]]:
    """Return text safe to embed in a prompt, plus the detections. Sentences containing a hit are removed."""
    raise NotImplementedError("Implementation not included in the public scaffold.")


def envelope(field: str, text: str) -> tuple[str, list[dict]]:
    raise NotImplementedError("Implementation not included in the public scaffold.")
