"""
services.media_service.app.ocr — OCR module using PaddleOCR.

Owner: Member 3 (Media & Explanation)

Extracts text from screenshots and images shared by users.
PaddleOCR supports multilingual text including Devanagari.

TODO:
    - [ ] Implement load_ocr_model (lazy load PaddleOCR on first call)
    - [ ] Implement decode_image_b64 (base64 → PIL Image → numpy array)
    - [ ] Implement run_ocr (run PaddleOCR, merge text blocks, return string + confidence)
    - [ ] Handle rotated images (auto-orient)
    - [ ] Handle images with no text gracefully
    - [ ] Add language hint support for PaddleOCR
"""

from __future__ import annotations

from typing import Any

_ocr_model = None  # module-level PaddleOCR instance (lazy loaded)


def load_ocr_model(lang: str = "en") -> None:
    """Load PaddleOCR model into the module-level cache.

    Args:
        lang: Language code for OCR ('en', 'hi', etc.).

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError(
        "TODO: implement load_ocr_model (import paddleocr here, not at top level)"
    )


def run_ocr(image_b64: str) -> dict[str, Any]:
    """Extract text from a base64-encoded image.

    Args:
        image_b64: Base64-encoded PNG or JPEG string.

    Returns:
        Dictionary with 'text' (str) and 'confidence' (float 0–1).

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement run_ocr")
