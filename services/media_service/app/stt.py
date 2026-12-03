"""
services.media_service.app.stt — Speech-to-text module using Whisper / IndicConformer.

Owner: Member 3 (Media & Explanation)

Transcribes audio clips shared by users (call recordings, voice messages).
Primary model: OpenAI Whisper (multilingual). Fallback / Indian language
specialist: AI4Bharat IndicConformer.

TODO:
    - [ ] Implement load_whisper_model (lazy load on first call)
    - [ ] Implement decode_audio_b64 (base64 → temp WAV file)
    - [ ] Implement run_stt (run Whisper, return transcript + detected language + confidence)
    - [ ] Implement run_indic_stt (call AI4Bharat IndicConformer via Bhashini API)
    - [ ] Add language routing: use IndicConformer for 'hi' and regional, Whisper for 'en'
    - [ ] Clean up temp audio files after processing
"""

from __future__ import annotations

from typing import Any

_whisper_model = None  # module-level Whisper model (lazy loaded)


def load_whisper_model(model_size: str = "base") -> None:
    """Load OpenAI Whisper model into the module-level cache.

    Args:
        model_size: Whisper model size ('tiny', 'base', 'small', 'medium').

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError(
        "TODO: implement load_whisper_model (import whisper here, not at top level)"
    )


def run_stt(audio_b64: str, language: str | None = None) -> dict[str, Any]:
    """Transcribe a base64-encoded audio clip.

    Args:
        audio_b64: Base64-encoded WAV or MP3 string.
        language: Optional language hint ('en', 'hi', 'hinglish').

    Returns:
        Dictionary with 'transcript' (str), 'language_detected' (str), 'confidence' (float).

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement run_stt")
