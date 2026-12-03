"""
services.api.app.core.input_router — Routes incoming content to the correct pre-processing path.

Owner: Member 4 (App, Bot & Integration)

The InputRouter inspects the request's `type` field and dispatches to the
appropriate handler (text passthrough, URL passthrough, media_service call for
images/audio, or QR decode).

TODO:
    - [ ] Implement route() — dispatch to correct handler by InputType
    - [ ] Implement _handle_text — passthrough + normalisation
    - [ ] Implement _handle_url — passthrough + URL normalisation
    - [ ] Implement _handle_image — call media_service /ocr, return extracted text
    - [ ] Implement _handle_audio — call media_service /stt, return transcript
    - [ ] Add timeout and retry logic for media_service calls
"""

from __future__ import annotations

from typing import Any


class InputRouter:
    """Dispatches incoming content to the correct pre-processing path.

    Args:
        media_service_url: Base URL of the media_service (e.g. http://media_service:8002).
    """

    def __init__(self, media_service_url: str) -> None:
        raise NotImplementedError("TODO: implement InputRouter.__init__")

    async def route(
        self, input_type: str, content: str, language: str | None = None
    ) -> dict[str, Any]:
        """Route the input to the correct handler and return normalised text + metadata.

        Args:
            input_type: One of 'text', 'url', 'image', 'audio'.
            content: Raw content string (text/URL) or base64-encoded binary.
            language: Optional language hint.

        Returns:
            Dictionary with 'text' (extracted text), 'urls' (list), 'input_type'.

        Raises:
            NotImplementedError: Until implemented.
        """
        raise NotImplementedError("TODO: implement InputRouter.route")
