"""
services.api.app.core.extractors — Entity extraction from pre-processed text.

Owner: Member 2 (Link & Risk Engine)

Extracts structured entities (URLs, phone numbers, UPI IDs, amounts) from
normalised text using regular expressions. These entities are passed to the
URL model and rules engine.

TODO:
    - [ ] Implement extract_urls (regex for http/https and bare domains)
    - [ ] Implement extract_phone_numbers (Indian 10-digit numbers)
    - [ ] Implement extract_upi_ids (regex for UPI ID patterns)
    - [ ] Implement extract_amounts (regex for Rs/INR/₹ followed by numbers)
    - [ ] Implement extract_all (combines all extractors into one call)
"""

from __future__ import annotations


def extract_urls(text: str) -> list[str]:
    """Extract all URLs from text.

    Args:
        text: Normalised message text.

    Returns:
        List of URL strings found in the text.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement extract_urls")


def extract_phone_numbers(text: str) -> list[str]:
    """Extract Indian mobile phone numbers (10-digit, optionally prefixed with +91).

    Args:
        text: Normalised message text.

    Returns:
        List of phone number strings.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement extract_phone_numbers")


def extract_upi_ids(text: str) -> list[str]:
    """Extract UPI IDs (format: alphanumeric@provider).

    Args:
        text: Normalised message text.

    Returns:
        List of UPI ID strings.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement extract_upi_ids")


def extract_amounts(text: str) -> list[float]:
    """Extract rupee amounts from text.

    Handles formats: Rs 5,00,000 / INR 500 / ₹199.

    Args:
        text: Normalised message text.

    Returns:
        List of float amounts.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement extract_amounts")


def extract_all(text: str) -> dict[str, list]:
    """Run all extractors and return a combined dictionary.

    Args:
        text: Normalised message text.

    Returns:
        Dictionary with keys: urls, phone_numbers, upi_ids, amounts.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement extract_all")
