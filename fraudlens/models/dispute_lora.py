"""LoRA fine-tune of a small open instruct LLM to classify card-dispute narratives into reason-code categories.

Formulation: multiple choice. The prompt lists six categories as options A-F; the model answers with one letter.
Base and tuned models are evaluated identically by comparing next-token log-probabilities of the six letters,
so the comparison is fair and the output is a proper probability distribution (useful as a confidence score).
All narratives are PII-redacted before training and inference.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import torch

from fraudlens.data.generate import REASON_CODES

LABELS = list(REASON_CODES)
LETTERS = "ABCDEF"


def device() -> str:
    raise NotImplementedError("Implementation not included in the public scaffold.")


def clean_text(text: str) -> str:
    raise NotImplementedError("Implementation not included in the public scaffold.")


def build_prompt(tok, text: str) -> str:
    raise NotImplementedError("Implementation not included in the public scaffold.")


def load_base(name: str):
    raise NotImplementedError("Implementation not included in the public scaffold.")


def letter_ids(tok) -> list[int]:
    raise NotImplementedError("Implementation not included in the public scaffold.")


@torch.no_grad()
def predict_proba(tok, model, texts: list[str], batch: int = 16) -> np.ndarray:
    raise NotImplementedError("Implementation not included in the public scaffold.")


def train_lora(
    tok, model, train: pd.DataFrame, epochs: int, lr: float = 0.0002, batch: int = 8, r: int = 8, log=print
):
    raise NotImplementedError("Implementation not included in the public scaffold.")


def evaluate(proba: np.ndarray, df: pd.DataFrame) -> dict:
    raise NotImplementedError("Implementation not included in the public scaffold.")


class DisputeClassifier:
    """Inference wrapper used by the agent tool `classify_dispute`."""

    def __init__(self, adapter_dir: Path):
        raise NotImplementedError("Implementation not included in the public scaffold.")

    def classify(self, text: str, network: str) -> dict:
        raise NotImplementedError("Implementation not included in the public scaffold.")
