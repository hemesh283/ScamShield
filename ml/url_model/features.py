"""
ml.url_model.features — Hand-crafted feature extraction for URL risk scoring.

Owner: Member 2 (Link & Risk Engine)

TODO:
    - [ ] Implement url_length feature
    - [ ] Implement entropy feature (character-level Shannon entropy)
    - [ ] Implement tld_risk_score (map TLD to a risk bucket)
    - [ ] Implement subdomain_depth
    - [ ] Implement is_ip_based_domain
    - [ ] Implement domain_age_days (via whois; handle failures gracefully)
    - [ ] Implement in_blocklist (check against local blocklist file + Google Safe Browsing API)
    - [ ] Implement brand_levenshtein_distance (min distance to a list of known Indian brands)
    - [ ] Implement extract_all_features (combines all above into a single feature vector)
    - [ ] Add unit tests in ml/tests/test_url_features.py
"""

from __future__ import annotations


def url_length(url: str) -> int:
    """Return the total character length of the URL.

    Args:
        url: Raw URL string.

    Returns:
        Integer character count.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement url_length")


def entropy(url: str) -> float:
    """Compute character-level Shannon entropy of the URL.

    High entropy may indicate obfuscation or random subdomain generation.

    Args:
        url: Raw URL string.

    Returns:
        Float entropy value in bits.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement entropy")


def tld_risk_score(url: str) -> float:
    """Return a risk score for the TLD of the URL.

    Common TLDs like .com, .in get low scores; rare or abused TLDs get high scores.

    Args:
        url: Raw URL string.

    Returns:
        Float in [0.0, 1.0].

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement tld_risk_score")


def subdomain_depth(url: str) -> int:
    """Return the number of subdomain levels (dots in the hostname minus 1).

    Args:
        url: Raw URL string.

    Returns:
        Integer subdomain depth (0 for a bare domain like 'example.com').

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement subdomain_depth")


def is_ip_based_domain(url: str) -> bool:
    """Return True if the URL uses an IP address instead of a domain name.

    Args:
        url: Raw URL string.

    Returns:
        Boolean.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement is_ip_based_domain")


def domain_age_days(url: str) -> int | None:
    """Return the age of the domain in days via WHOIS lookup.

    Returns None if the WHOIS lookup fails or the domain is not found.

    Args:
        url: Raw URL string.

    Returns:
        Integer age in days, or None.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement domain_age_days")


def in_blocklist(url: str, blocklist_path: str | None = None) -> bool:
    """Return True if the URL or its domain appears in a blocklist.

    Checks a local blocklist file and optionally the Google Safe Browsing API.

    Args:
        url: Raw URL string.
        blocklist_path: Optional path to a local blocklist text file (one domain per line).

    Returns:
        Boolean.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement in_blocklist")


def brand_levenshtein_distance(url: str, brand_list: list[str] | None = None) -> int:
    """Return the minimum Levenshtein distance between the URL's domain and known brands.

    Small distances (1–2) indicate a potential brand-spoofing domain.

    Args:
        url: Raw URL string.
        brand_list: List of known legitimate brand domain names. Defaults to built-in list.

    Returns:
        Minimum integer distance.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement brand_levenshtein_distance")


def extract_all_features(
    url: str, blocklist_path: str | None = None
) -> dict[str, float | int | bool]:
    """Extract all URL features and return as a flat dictionary.

    This is the function called by the XGBoost training and inference pipelines.

    Args:
        url: Raw URL string.
        blocklist_path: Optional path to local blocklist.

    Returns:
        Dictionary mapping feature name to numeric value.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement extract_all_features")
