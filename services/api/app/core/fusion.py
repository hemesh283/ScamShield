"""
services.api.app.core.fusion — Fusion layer that combines all detector signals.

Owner: Member 2 (Link & Risk Engine)

Takes probabilities and flags from the text model, URL model and rules engine
and returns a final risk_score (0–100) and verdict.

The fusion model is loaded from ml/artifacts/fusion/ at startup (lazy loading).

TODO:
    - [ ] Implement load_fusion_model (load from ONNX or pickle on first call)
    - [ ] Implement fuse (combine signals → risk_score + verdict)
    - [ ] Implement _build_feature_vector (assemble inputs for the fusion model)
    - [ ] Handle missing URL signals gracefully (no URL in message)
    - [ ] Add calibration: ensure risk_score is well-calibrated
"""

from __future__ import annotations

from typing import Any


class FusionResult:
    """Result of the fusion step."""

    def __init__(self, verdict: str, risk_score: int, reasons: list[str]) -> None:
        self.verdict = verdict
        self.risk_score = risk_score
        self.reasons = reasons


def fuse(
    text_binary_prob: float,
    text_scam_type: str,
    url_risk_prob: float | None,
    rules_flags: Any,
) -> FusionResult:
    """Combine all detector signals into a single verdict and risk score.

    Args:
        text_binary_prob: Scam probability from the text model (0.0–1.0).
        text_scam_type: Predicted scam type string.
        url_risk_prob: URL model risk probability (None if no URLs present).
        rules_flags: RulesResult namedtuple from rules.run_all_rules.

    Returns:
        FusionResult with verdict, risk_score and reasons list.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement fuse")
