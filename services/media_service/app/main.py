"""
services.media_service.app.main — FastAPI entry point for the Media Processing Service.

Owner: Member 3 (Media & Explanation)

Endpoints:
    GET  /health    — liveness probe
    POST /ocr       — extract text from image (501 until implemented)
    POST /stt       — transcribe audio (501 until implemented)
    POST /qr        — decode QR code (501 until implemented)
"""

from __future__ import annotations

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI(
    title="Scam Shield Media Service",
    description="OCR, speech-to-text and QR decoding for the Scam Shield pipeline.",
    version="0.1.0",
)


# ---------------------------------------------------------------------------
# Request schemas (inline)
# ---------------------------------------------------------------------------


class OcrRequest(BaseModel):
    image_b64: str


class SttRequest(BaseModel):
    audio_b64: str
    language: str | None = None


class QrRequest(BaseModel):
    image_b64: str


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------


@app.get("/health", tags=["meta"])
async def health() -> dict[str, str]:
    """Liveness probe."""
    return {"status": "ok", "service": "media_service"}


@app.post("/ocr", status_code=501, tags=["media"])
async def run_ocr(body: OcrRequest) -> JSONResponse:
    """Extract text from a base64-encoded image using PaddleOCR. Returns 501 until implemented."""
    return JSONResponse(
        status_code=501,
        content={"detail": "OCR not implemented yet."},
    )


@app.post("/stt", status_code=501, tags=["media"])
async def run_stt(body: SttRequest) -> JSONResponse:
    """Transcribe a base64-encoded audio clip. Returns 501 until implemented."""
    return JSONResponse(
        status_code=501,
        content={"detail": "STT not implemented yet."},
    )


@app.post("/qr", status_code=501, tags=["media"])
async def decode_qr(body: QrRequest) -> JSONResponse:
    """Decode a QR code from a base64-encoded image. Returns 501 until implemented."""
    return JSONResponse(
        status_code=501,
        content={"detail": "QR decoding not implemented yet."},
    )
