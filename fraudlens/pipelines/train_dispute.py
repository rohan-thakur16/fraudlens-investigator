"""Base-vs-LoRA evaluation for dispute reason-code classification; logs to MLflow and runs the eval gate.

python -m fraudlens.pipelines.train_dispute [--scale small|full] [--force-promote]
"""

from __future__ import annotations

from fraudlens.config import SEED


def split(d, seed=SEED):
    raise NotImplementedError("Implementation not included in the public scaffold.")


def main():
    raise NotImplementedError("Implementation not included in the public scaffold.")


if __name__ == "__main__":
    main()
