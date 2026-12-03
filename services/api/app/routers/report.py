"""
services.api.app.routers.report — POST /report router.

Owner: Member 4 (App, Bot & Integration)

TODO:
    - [ ] Validate content_hash format (SHA-256 hex)
    - [ ] Store the report in PostgreSQL (via db/models.py)
    - [ ] Queue submission to Chakshu / 1930 / cybercrime portal (async worker)
    - [ ] Rate-limit per IP to prevent abuse
    - [ ] Return ReportResponse with submission status
"""

from __future__ import annotations

from fastapi import APIRouter
from fastapi.responses import JSONResponse

from app.schemas import ReportRequest

router = APIRouter(tags=["reporting"])


@router.post("/report", status_code=501, response_model=None)
async def submit_report(body: ReportRequest) -> JSONResponse:
    """Submit a user fraud report to external channels.

    Returns HTTP 501 until the reporting pipeline is implemented.
    """
    return JSONResponse(
        status_code=501,
        content={"detail": "Not implemented yet. Reporting pipeline is under construction."},
    )
