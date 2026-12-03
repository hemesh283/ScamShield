"""
services.ml_service.app.main — FastAPI application entry point for the ML Inference Service.

Owner: Member 2 (Link & Risk Engine)

Endpoints:
    GET  /health          — liveness probe
    POST /predict/text    — text classification (501 until implemented)
    POST /predict/url     — URL risk scoring (501 until implemented)
"""

from __future__ import annotations

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI(
    title="Scam Shield ML Service",
    description="Text classification and URL risk scoring inference service.",
    version="0.1.0",
)


# ---------------------------------------------------------------------------
# Request schemas (inline — no dependency on api service)
# ---------------------------------------------------------------------------


class TextPredictRequest(BaseModel):
    text: str
    language: str | None = None


class UrlPredictRequest(BaseModel):
    url: str


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------


@app.get("/health", tags=["meta"])
async def health() -> dict[str, str]:
    """Liveness probe."""
    return {"status": "ok", "service": "ml_service"}


@app.post("/predict/text", status_code=501, tags=["inference"])
async def predict_text(body: TextPredictRequest) -> JSONResponse:
    """Run the text classification model. Returns 501 until implemented."""
    return JSONResponse(
        status_code=501,
        content={"detail": "Text inference not implemented yet."},
    )


@app.post("/predict/url", status_code=501, tags=["inference"])
async def predict_url(body: UrlPredictRequest) -> JSONResponse:
    """Run the URL risk model. Returns 501 until implemented."""
    return JSONResponse(
        status_code=501,
        content={"detail": "URL inference not implemented yet."},
    )
