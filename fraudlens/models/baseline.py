"""Gradient-boosted tree baseline. Uses LightGBM when its native library loads (Linux/Docker, or macOS with
libomp available); otherwise falls back to scikit-learn's HistGradientBoosting, the same histogram-GBDT algorithm."""

from __future__ import annotations

import numpy as np
import pandas as pd

try:
    import lightgbm as lgb

    ENGINE = "lightgbm"
except OSError:
    lgb = None
    ENGINE = "sklearn-hgb"


def _matrix(df: pd.DataFrame, vocab: dict) -> np.ndarray:
    raise NotImplementedError("Implementation not included in the public scaffold.")


def train_gbdt(train: pd.DataFrame, val: pd.DataFrame, seed: int = 0):
    raise NotImplementedError("Implementation not included in the public scaffold.")


def predict_gbdt(model, vocab, df: pd.DataFrame) -> np.ndarray:
    raise NotImplementedError("Implementation not included in the public scaffold.")
