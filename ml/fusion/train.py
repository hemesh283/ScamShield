"""
ml.fusion.train — Training script for the fusion / stacking model.

Owner: Member 2 (Link & Risk Engine)

The fusion model combines:
  - text_model binary probability (float)
  - url_model risk probability (float, 0.0 if no URL)
  - rules engine flags (int bitmask or list of booleans)
  - community report count (int)

into a final calibrated probability and verdict.

TODO:
    - [ ] Collect meta-features from all detectors on the validation set
    - [ ] Train LogisticRegression fusion model (simple, interpretable)
    - [ ] Optionally train a stacking ensemble (StackingClassifier)
    - [ ] Calibrate probabilities (Platt scaling / isotonic regression)
    - [ ] Save fusion model to ml/artifacts/fusion/
    - [ ] Define verdict thresholds: 0–30 safe, 31–60 suspicious, 61–100 scam
"""

from __future__ import annotations

from pathlib import Path
from typing import Any


def build_meta_features(
    text_probs: list[float],
    url_probs: list[float],
    rules_flags: list[list[bool]],
    report_counts: list[int],
) -> Any:
    """Assemble the meta-feature matrix for the fusion model.

    Args:
        text_probs: Text model scam probabilities.
        url_probs: URL model risk probabilities (0.0 for inputs without URLs).
        rules_flags: Per-sample list of boolean rule flags.
        report_counts: Community report counts per sample.

    Returns:
        2-D numpy array of shape (n_samples, n_meta_features).

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement build_meta_features")


def train(meta_features: Any, labels: list[int], output_dir: Path) -> None:
    """Train and save the fusion model.

    Args:
        meta_features: 2-D feature array from build_meta_features.
        labels: Ground-truth binary labels (0 = safe, 1 = scam).
        output_dir: Directory to save the trained model.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement train")


def score_to_verdict(risk_score: int) -> str:
    """Convert a 0–100 risk score to a verdict string.

    Args:
        risk_score: Integer in [0, 100].

    Returns:
        'safe', 'suspicious', or 'scam'.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement score_to_verdict")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="ml/artifacts/fusion")
    args = parser.parse_args()
    # TODO: load pre-computed meta-features and train
    raise NotImplementedError("TODO: implement __main__ training entry point")
