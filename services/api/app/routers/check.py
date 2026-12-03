"""
services.api.app.routers.check — POST /check router.

Owner: Member 4 (App, Bot & Integration)

TODO:
    - [ ] Wire up InputRouter to dispatch to the correct pre-processing path
    - [ ] Call media_service if input type is image / audio / qr
    - [ ] Call extractors.py to pull links, phone numbers, UPI IDs, amounts
    - [ ] Call ml_service for text and URL predictions
    - [ ] Call rules.py for hard-coded signal flags
    - [ ] Call fusion.py to combine signals into risk_score + verdict
    - [ ] Call explain.py to generate the LLM explanation
    - [ ] Return CheckResponse
"""

from __future__ import annotations

from fastapi import APIRouter
from fastapi.responses import JSONResponse

from app.schemas import CheckRequest

router = APIRouter(tags=["detection"])


@router.post("/check", status_code=501, response_model=None)
async def check_content(body: CheckRequest) -> JSONResponse:
    """Submit content for scam analysis.

    Returns HTTP 501 until the pipeline is fully implemented.
    """
    return JSONResponse(
        status_code=501,
        content={"detail": "Not implemented yet. Pipeline is under construction."},
    )
