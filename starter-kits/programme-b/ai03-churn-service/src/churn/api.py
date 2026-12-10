"""FastAPI service: uvicorn churn.api:app

Contract (the hidden tests use it):
GET  /health   -> 200 {"status": "ok", "model_version": "..."}
POST /predict  {"customer_id": "CUS000123", "as_of": "2026-03-01"}   (as_of optional)
               -> 200 {"customer_id", "probability", "decision", "model_version"}
               decision is "contact" or "no_contact"
               -> 422 for a malformed customer_id or date, 404 for an unknown customer
"""

from __future__ import annotations

from fastapi import FastAPI

app = FastAPI(title="Churn prediction service")


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "model_version": "none"}


# TODO: load models/model.joblib once at startup and add POST /predict with a
# Pydantic request model that validates customer_id (CUS followed by 6 digits).
