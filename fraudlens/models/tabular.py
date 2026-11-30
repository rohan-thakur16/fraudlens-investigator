"""PyTorch tabular fraud model: categorical embeddings + MLP, imbalance-aware loss, Platt calibration.

The model outputs a raw logit; a 2-parameter Platt scaler fitted on the validation month maps it to a calibrated
probability. Imbalance is handled with a positive-class weight in the loss (which deliberately biases raw scores
upward) plus calibration afterwards to recover honest probabilities.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from torch import nn


@dataclass
class Preprocessor:
    mean: dict = field(default_factory=dict)
    std: dict = field(default_factory=dict)
    vocab: dict = field(default_factory=dict)

    def fit(self, df: pd.DataFrame) -> Preprocessor:
        raise NotImplementedError("Implementation not included in the public scaffold.")

    def transform(self, df: pd.DataFrame) -> tuple[torch.Tensor, torch.Tensor]:
        raise NotImplementedError("Implementation not included in the public scaffold.")

    def to_json(self) -> dict:
        raise NotImplementedError("Implementation not included in the public scaffold.")

    @classmethod
    def from_json(cls, d: dict) -> Preprocessor:
        raise NotImplementedError("Implementation not included in the public scaffold.")


class FraudMLP(nn.Module):
    def __init__(
        self, n_num: int, cat_sizes: list[int], emb_dim: int = 6, hidden=(128, 64), dropout: float = 0.15
    ):
        raise NotImplementedError("Implementation not included in the public scaffold.")

    def forward(self, x_num: torch.Tensor, x_cat: torch.Tensor) -> torch.Tensor:
        raise NotImplementedError("Implementation not included in the public scaffold.")


class PlattScaler(nn.Module):
    def __init__(self):
        raise NotImplementedError("Implementation not included in the public scaffold.")

    def forward(self, logits):
        raise NotImplementedError("Implementation not included in the public scaffold.")

    def fit(self, logits: torch.Tensor, y: torch.Tensor) -> PlattScaler:
        raise NotImplementedError("Implementation not included in the public scaffold.")


def train_mlp(
    train: pd.DataFrame,
    val: pd.DataFrame,
    epochs: int = 12,
    batch: int = 1024,
    lr: float = 0.002,
    seed: int = 0,
    log=print,
) -> dict:
    raise NotImplementedError("Implementation not included in the public scaffold.")


class FraudScorer:
    """Loads a trained model directory and scores feature rows. Used by the API and the agent's tool."""

    def __init__(self, model_dir: Path):
        raise NotImplementedError("Implementation not included in the public scaffold.")

    def logits(self, df: pd.DataFrame) -> torch.Tensor:
        raise NotImplementedError("Implementation not included in the public scaffold.")

    def predict_proba(self, df: pd.DataFrame) -> np.ndarray:
        raise NotImplementedError("Implementation not included in the public scaffold.")

    def explain(self, row: pd.DataFrame, top_k: int = 5) -> list[dict]:
        """Gradient x input attribution on standardised numeric features (local, approximate explanation)."""
        raise NotImplementedError("Implementation not included in the public scaffold.")


def save_model(out: dict, model_dir: Path, thresholds: dict, metrics: dict):
    raise NotImplementedError("Implementation not included in the public scaffold.")
