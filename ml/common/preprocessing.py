"""
ml.common.preprocessing — Text normalisation and feature extraction helpers.

Owner: Member 1 (ML Lead – Data & Text Model)

TODO:
    - [ ] Implement Unicode normalisation (NFC, strip zero-width chars)
    - [ ] Implement Devanagari ↔ Latin transliteration (use indic-transliteration)
    - [ ] Implement phone number and URL masking for safe logging
    - [ ] Implement extraction of links, phone numbers, UPI IDs, amounts
    - [ ] Add language detection (langdetect or Bhashini)
    - [ ] Write unit tests in ml/tests/
"""

from __future__ import annotations

from typing import NamedTuple


class ExtractedFeatures(NamedTuple):
    """Container for entities extracted from a raw message."""

    text_clean: str
    urls: list[str]
    phone_numbers: list[str]
    upi_ids: list[str]
    amounts: list[float]
    language_hint: str | None


def normalise_text(text: str) -> str:
    """Normalise raw message text for model input.

    Steps: strip leading/trailing whitespace, collapse repeated whitespace,
    NFC Unicode normalisation, remove zero-width characters.

    Args:
        text: Raw message string.

    Returns:
        Normalised text string.

    Raises:
        NotImplementedError: Until this function is implemented.
    """
    raise NotImplementedError("TODO: implement normalise_text")


def extract_features(text: str) -> ExtractedFeatures:
    """Extract structured entities from a message.

    Extracts URLs, phone numbers (Indian 10-digit), UPI IDs, and rupee amounts
    using regular expressions.

    Args:
        text: Raw or normalised message string.

    Returns:
        ExtractedFeatures namedtuple.

    Raises:
        NotImplementedError: Until this function is implemented.
    """
    raise NotImplementedError("TODO: implement extract_features")


def detect_language(text: str) -> str:
    """Detect the language of a text snippet.

    Returns an ISO 639-1 code or 'hinglish' for Hindi in Latin script.

    Args:
        text: Input text.

    Returns:
        Language code string (e.g. 'en', 'hi', 'hinglish').

    Raises:
        NotImplementedError: Until this function is implemented.
    """
    raise NotImplementedError("TODO: implement detect_language")


def anonymise_text(text: str) -> str:
    """Replace personal identifiers with placeholder tokens.

    Replaces phone numbers with '98XXXXXXXX', Aadhaar with 'XXXX-XXXX-XXXX',
    names with '[NAME]', etc.  Used before logging or storing messages.

    Args:
        text: Raw message string.

    Returns:
        Anonymised string safe for logging.

    Raises:
        NotImplementedError: Until this function is implemented.
    """
    raise NotImplementedError("TODO: implement anonymise_text")
