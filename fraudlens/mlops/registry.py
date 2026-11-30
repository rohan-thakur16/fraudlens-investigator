"""MLflow tracking + model registry with an evaluation gate.

Every training run is logged to MLflow (sqlite backend, local). A candidate is registered as a new model version,
then the gate compares it with the current `champion` alias. Promotion happens only if no gated metric regresses
by more than its tolerance AND absolute floors are met. The decision (with reasons) is written to reports/ and
logged to the run, so every promotion is auditable.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import mlflow


def setup(experiment: str):
    raise NotImplementedError("Implementation not included in the public scaffold.")


@dataclass
class GateRule:
    metric: str
    higher_is_better: bool = True
    max_regression: float = 0.01
    floor: float | None = None


GATES = {
    "fraudlens-tabular": [
        GateRule("test_pr_auc", True, 0.01, 0.3),
        GateRule("test_recall_at_p80", True, 0.03),
        GateRule("test_ece", False, 0.005, 0.02),
    ],
    "fraudlens-dispute-lora": [
        GateRule("tuned_accuracy", True, 0.01, 0.7),
        GateRule("tuned_macro_f1", True, 0.02),
    ],
}


class _DirModel(mlflow.pyfunc.PythonModel):
    """Thin pyfunc wrapper so a model directory can be versioned in the MLflow registry."""

    def predict(self, context, model_input, params=None):
        raise NotImplementedError("Implementation not included in the public scaffold.")


def evaluate_gate(name: str, candidate: dict, champion: dict | None) -> dict:
    raise NotImplementedError("Implementation not included in the public scaffold.")


def register_and_gate(name: str, run_id: str, model_dir: Path, metrics: dict, force: bool = False) -> dict:
    """Register model_dir as a new version of `name`; promote to champion if the gate passes."""
    raise NotImplementedError("Implementation not included in the public scaffold.")
