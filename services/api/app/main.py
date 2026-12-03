"""
services.api.app.main — FastAPI application entry point for the API Gateway.

Owner: Member 4 (App, Bot & Integration)

Endpoints:
    GET  /health    — liveness probe (returns 200)
    POST /check     — submit content for scam analysis (returns 501 until implemented)
    POST /report    — submit a user fraud report (returns 501 until implemented)
"""

from __future__ import annotations

from fastapi import FastAPI

from app.routers import check, report

app = FastAPI(
    title="Scam Shield API",
    description="AI-based multilingual scam detection for Indian users.",
    version="0.1.0",
)

app.include_router(check.router)
app.include_router(report.router)


@app.get("/health", tags=["meta"])
async def health() -> dict[str, str]:
    """Liveness probe — returns 200 when the service is up."""
    return {"status": "ok", "service": "api"}
