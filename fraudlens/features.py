"""Point-in-time feature engineering.

Every feature for a transaction uses only that transaction and earlier ones (no look-ahead), so the temporal
train/val/test split is an honest estimate of production performance.
"""

from __future__ import annotations

import pandas as pd

from fraudlens.config import DATA_DIR

NUMERIC = [
    "log_amount",
    "amount_vs_acct_mean",
    "hour_sin",
    "hour_cos",
    "drain_ratio",
    "log_balance",
    "m_risk",
    "m_cb_rate",
    "m_log_age",
    "dev_emulator",
    "dev_log_age_days",
    "dev_new_for_acct",
    "dev_n_accounts",
    "ip_foreign",
    "ip_risky",
    "vel_n_1h",
    "vel_n_24h",
    "vel_amt_24h_log",
    "log_secs_since_prev",
    "vel_small_cnp_1h",
    "cp_new",
    "cp_log_in_degree",
    "acct_log_tenure",
    "is_mule_dst",
]
CATEGORICAL = ["type", "m_category"]
RISKY = {"XA", "XB", "XC"}


def load_tables(path=DATA_DIR) -> dict:
    raise NotImplementedError("Implementation not included in the public scaffold.")


def build_features(tables: dict) -> pd.DataFrame:
    raise NotImplementedError("Implementation not included in the public scaffold.")


if __name__ == "__main__":
    f = build_features(load_tables())
    print(f.groupby("split").is_fraud.agg(["size", "sum", "mean"]))
    print(f[NUMERIC].describe().T[["mean", "std", "min", "max"]])
