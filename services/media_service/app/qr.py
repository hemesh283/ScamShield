"""
services.media_service.app.qr — QR code decoding module using pyzbar.

Owner: Member 3 (Media & Explanation)

Decodes QR codes embedded in images. Scammers frequently use QR codes to
redirect victims to phishing URLs or fake UPI payment requests.

TODO:
    - [ ] Implement decode_image_b64 (base64 → PIL Image → numpy array)
    - [ ] Implement decode_qr (use pyzbar to extract QR code content)
    - [ ] Classify decoded content type (URL, UPI payment, plain text)
    - [ ] Handle images with no QR code gracefully (return None)
    - [ ] Handle multiple QR codes in one image
"""

from __future__ import annotations

from typing import Any


def decode_qr(image_b64: str) -> dict[str, Any] | None:
    """Decode a QR code from a base64-encoded image.

    Args:
        image_b64: Base64-encoded PNG or JPEG string.

    Returns:
        Dictionary with 'decoded_text' (str) and 'type' (str), or None if no QR found.
        Type is one of: 'url', 'upi_payment', 'phone', 'text'.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement decode_qr (import pyzbar here, not at top level)")


def classify_qr_content(decoded_text: str) -> str:
    """Classify the type of content decoded from a QR code.

    Args:
        decoded_text: Raw decoded string from the QR code.

    Returns:
        Content type string: 'url', 'upi_payment', 'phone', or 'text'.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement classify_qr_content")
