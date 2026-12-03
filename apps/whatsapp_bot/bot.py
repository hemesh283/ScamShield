"""
apps.whatsapp_bot.bot — WhatsApp Cloud API webhook and message handler.

Owner: Member 4 (App, Bot & Integration)

This FastAPI app receives webhook events from the WhatsApp Cloud API, forwards
messages to the Scam Shield API (services/api POST /check), and replies to the
user with the verdict.

TODO:
    - [ ] Implement verify_webhook (GET /webhook — verify token handshake)
    - [ ] Implement receive_message (POST /webhook — parse incoming message)
    - [ ] Implement call_scam_shield_api (POST to services/api /check)
    - [ ] Implement format_reply (verdict + score + explanation + report links)
    - [ ] Implement send_whatsapp_reply (call WhatsApp Cloud API send message)
    - [ ] Handle image, audio and document message types (forward to media_service)
    - [ ] Add request signature verification (X-Hub-Signature-256)
"""

from __future__ import annotations

import os

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, PlainTextResponse

app = FastAPI(title="Scam Shield WhatsApp Bot", version="0.1.0")

VERIFY_TOKEN = os.getenv("WHATSAPP_VERIFY_TOKEN", "changeme")


@app.get("/webhook")
async def verify_webhook(request: Request) -> PlainTextResponse:
    """WhatsApp webhook verification handshake (GET).

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement verify_webhook")


@app.post("/webhook")
async def receive_message(request: Request) -> JSONResponse:
    """Receive incoming WhatsApp messages and return a verdict reply.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement receive_message")


async def call_scam_shield_api(input_type: str, content: str, language: str | None = None) -> dict:
    """Call services/api POST /check and return the response dict.

    Args:
        input_type: 'text', 'url', 'image', or 'audio'.
        content: Message content or base64 binary.
        language: Optional language hint.

    Returns:
        CheckResponse dictionary.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement call_scam_shield_api")


def format_reply(check_response: dict) -> str:
    """Format the API response into a plain-text WhatsApp reply.

    Args:
        check_response: CheckResponse dictionary from the API.

    Returns:
        Formatted reply string.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement format_reply")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=5000)
