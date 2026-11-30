"""Population Stability Index drift check against the training distribution.

PSI < 0.1 stable, 0.1-0.25 moderate shift (investigate), > 0.25 significant shift (retrain / review).
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

BINS = 10


def save_reference(train: pd.DataFrame, path: Path):
    raise NotImplementedError("Implementation not included in the public scaffold.")


def psi(ref_dist, cur_dist, eps: float = 0.0001) -> float:
    raise NotImplementedError("Implementation not included in the public scaffold.")


def check(current: pd.DataFrame, ref_path: Path) -> dict:
    raise NotImplementedError("Implementation not included in the public scaffold.")
