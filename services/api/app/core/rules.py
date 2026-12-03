"""
services.api.app.core.rules — Hard-coded rules and community report signals.

Owner: Member 2 (Link & Risk Engine)

The rules engine applies deterministic heuristics that are fast and
interpretable. Its output is a list of boolean flags fed into the fusion model.

TODO:
    - [ ] Implement has_otp_request_pattern (regex for "OTP", "PIN", etc.)
    - [ ] Implement has_urgency_keywords (time-pressure phrases)
    - [ ] Implement has_authority_keywords (CBI, police, bank name, etc.)
    - [ ] Implement has_payment_request (UPI/bank request patterns)
    - [ ] Implement has_suspicious_domain (check extracted URLs against quick heuristics)
    - [ ] Implement get_community_report_count (query Redis / DB)
    - [ ] Implement run_all_rules (returns RulesResult)
"""

from __future__ import annotations

from typing import NamedTuple


class RulesResult(NamedTuple):
    """Container for all rule engine outputs."""

    has_otp_request: bool
    has_urgency: bool
    has_authority_impersonation: bool
    has_payment_request: bool
    has_suspicious_domain: bool
    community_report_count: int
    matched_rule_names: list[str]


def run_all_rules(
    text: str,
    urls: list[str],
    phone_numbers: list[str],
    upi_ids: list[str],
) -> RulesResult:
    """Run all hard-coded rules against extracted entities.

    Args:
        text: Normalised message text.
        urls: Extracted URLs.
        phone_numbers: Extracted phone numbers.
        upi_ids: Extracted UPI IDs.

    Returns:
        RulesResult namedtuple with individual flags and matched rule names.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement run_all_rules")
