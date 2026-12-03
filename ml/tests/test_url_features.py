"""
ml.tests.test_url_features — Unit tests for ml.url_model.features.

Owner: Member 2 (Link & Risk Engine)

These tests use only standard library functions and do not require heavy ML
dependencies. They serve as smoke tests for the feature engineering logic.

Run with: pytest ml/tests/ -v
"""

from __future__ import annotations

import os
import sys

# Allow running from the repo root or from the ml/ directory
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

import pytest

# ---------------------------------------------------------------------------
# Placeholder tests — replace NotImplementedError skips with real assertions
# once features.py is implemented.
# ---------------------------------------------------------------------------


@pytest.mark.skip(reason="url_length not yet implemented")
def test_url_length_basic():
    from ml.url_model.features import url_length

    assert url_length("http://example.com") == len("http://example.com")


@pytest.mark.skip(reason="entropy not yet implemented")
def test_entropy_increases_with_randomness():
    from ml.url_model.features import entropy

    low_entropy = entropy("http://google.com")
    high_entropy = entropy("http://xkq7z3m9pf.example.com/a8b2c")
    assert high_entropy > low_entropy


@pytest.mark.skip(reason="subdomain_depth not yet implemented")
def test_subdomain_depth_bare_domain():
    from ml.url_model.features import subdomain_depth

    assert subdomain_depth("http://example.com/path") == 0


@pytest.mark.skip(reason="subdomain_depth not yet implemented")
def test_subdomain_depth_one_level():
    from ml.url_model.features import subdomain_depth

    assert subdomain_depth("http://login.example.com") == 1


@pytest.mark.skip(reason="is_ip_based_domain not yet implemented")
def test_is_ip_based_domain_true():
    from ml.url_model.features import is_ip_based_domain

    assert is_ip_based_domain("http://192.168.1.1/phish") is True


@pytest.mark.skip(reason="is_ip_based_domain not yet implemented")
def test_is_ip_based_domain_false():
    from ml.url_model.features import is_ip_based_domain

    assert is_ip_based_domain("http://example.com") is False


@pytest.mark.skip(reason="extract_all_features not yet implemented")
def test_extract_all_features_returns_dict():
    from ml.url_model.features import extract_all_features

    feats = extract_all_features("http://sbi-kyc.example-phish.com/login")
    assert isinstance(feats, dict)
    expected_keys = {"url_length", "entropy", "subdomain_depth", "is_ip_based"}
    assert expected_keys.issubset(feats.keys())
