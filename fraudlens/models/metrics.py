"""Evaluation metrics used everywhere (training reports, eval gate, README tables)."""

from __future__ import annotations

from sklearn.metrics import average_precision_score


def recall_at_precision(y, p, target: float) -> float:
    raise NotImplementedError("Implementation not included in the public scaffold.")


def threshold_for_precision(y, p, target: float) -> float:
    """Lowest threshold whose precision >= target (maximises recall at that precision)."""
    raise NotImplementedError("Implementation not included in the public scaffold.")


def ece(y, p, bins: int = 15) -> float:
    """Expected calibration error with equal-mass bins (more stable than equal-width at low base rates)."""
    raise NotImplementedError("Implementation not included in the public scaffold.")


def classification_report(y, p, precisions=(0.8, 0.5)) -> dict:
    raise NotImplementedError("Implementation not included in the public scaffold.")


def bootstrap_ci(y, p, fn=average_precision_score, n: int = 300, seed: int = 0) -> tuple[float, float]:
    raise NotImplementedError("Implementation not included in the public scaffold.")
