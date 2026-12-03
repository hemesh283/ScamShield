"""
services.ml_service.app.url_infer — Inference for the URL risk model.

Owner: Member 2 (Link & Risk Engine)

Loads the trained XGBoost / LightGBM model from ml/artifacts/url_model/ and
runs inference by extracting hand-crafted features and scoring them.

TODO:
    - [ ] Implement load_model (load pickle on startup)
    - [ ] Implement predict (extract_all_features → model.predict_proba)
    - [ ] Handle malformed URLs gracefully (return low-confidence score)
    - [ ] Integrate Google Safe Browsing API (async, with timeout)
    - [ ] Cache blocklist in memory, reload periodically
"""

from __future__ import annotations

from typing import Any

_model = None  # module-level model (lazy loaded)


def load_model(model_path: str) -> None:
    """Load the XGBoost / LightGBM model into the module-level cache.

    Args:
        model_path: Path to the saved model file (.pkl or .ubj).

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError(
        "TODO: implement load_model (import xgboost/lightgbm here, not at top level)"
    )


def predict(url: str) -> dict[str, Any]:
    """Score a single URL for phishing / scam risk.

    Args:
        url: Raw URL string.

    Returns:
        Dictionary with risk_prob and feature values.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement predict")
