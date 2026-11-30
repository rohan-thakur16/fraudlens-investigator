"""FastAPI backend for the analyst dashboard.

uvicorn fraudlens.api.app:app --port 8000
"""

from __future__ import annotations

from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from pydantic import BaseModel

from fraudlens.agent.tools import ToolBox
from fraudlens.config import ROOT

STATE: dict = {}
DASHBOARD = ROOT / "dashboard"


def demo_ids(tb: ToolBox) -> dict:
    """Deterministic demo picks from the held-out test period."""
    raise NotImplementedError("Implementation not included in the public scaffold.")


@asynccontextmanager
async def lifespan(app: FastAPI):
    raise NotImplementedError("Implementation not included in the public scaffold.")


app = FastAPI(
    title="FraudLens",
    version="0.1.0",
    lifespan=lifespan,
    description="Fraud & disputes investigation. Independent project; synthetic/public data only.",
)


class Decision(BaseModel):
    analyst: str
    approve: bool
    note: str = ""


class Reveal(BaseModel):
    analyst: str
    reason: str


def _case_path(case_id: str) -> Path:
    raise NotImplementedError("Implementation not included in the public scaffold.")


@app.get("/api/health")
def health():
    raise NotImplementedError("Implementation not included in the public scaffold.")


@app.get("/api/alerts")
def alerts(limit: int = 40):
    raise NotImplementedError("Implementation not included in the public scaffold.")


@app.get("/api/disputes")
def disputes(limit: int = 30):
    raise NotImplementedError("Implementation not included in the public scaffold.")


@app.post("/api/investigate/transaction/{txn_id}")
def investigate_txn(txn_id: str):
    raise NotImplementedError("Implementation not included in the public scaffold.")


@app.post("/api/investigate/dispute/{dispute_id}")
def investigate_dispute(dispute_id: str):
    raise NotImplementedError("Implementation not included in the public scaffold.")


@app.get("/api/cases")
def cases():
    raise NotImplementedError("Implementation not included in the public scaffold.")


@app.get("/api/cases/{case_id}")
def get_case(case_id: str):
    raise NotImplementedError("Implementation not included in the public scaffold.")


@app.post("/api/cases/{case_id}/decision")
def decide(case_id: str, body: Decision):
    raise NotImplementedError("Implementation not included in the public scaffold.")


@app.post("/api/cases/{case_id}/reveal")
def reveal(case_id: str, body: Reveal):
    """Re-identify redacted PII for an analyst. Requires a reason; every reveal is audited."""
    raise NotImplementedError("Implementation not included in the public scaffold.")


@app.get("/api/audit")
def audit(case_id: str | None = None):
    raise NotImplementedError("Implementation not included in the public scaffold.")


@app.get("/api/audit/verify")
def audit_verify():
    raise NotImplementedError("Implementation not included in the public scaffold.")


@app.get("/api/metrics")
def metrics():
    raise NotImplementedError("Implementation not included in the public scaffold.")


@app.get("/api/drift")
def drift_check():
    raise NotImplementedError("Implementation not included in the public scaffold.")


@app.get("/")
def index():
    raise NotImplementedError("Implementation not included in the public scaffold.")
