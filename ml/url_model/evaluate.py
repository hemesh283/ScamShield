"""
ml.url_model.evaluate — Evaluation script for the URL risk model.

Owner: Member 2 (Link & Risk Engine)

TODO:
    - [ ] Load saved model from ml/artifacts/url_model/
    - [ ] Load test URL dataset
    - [ ] Compute AUC-ROC, precision@k
    - [ ] Compute false-positive rate on known-safe domains
    - [ ] Print and save results
"""

from __future__ import annotations

from pathlib import Path
from typing import Any


def evaluate(model_path: Path, data_path: Path) -> dict[str, Any]:
    """Evaluate the URL risk model on a test dataset.

    Args:
        model_path: Path to the saved model file.
        data_path: Path to the test CSV.

    Returns:
        Dictionary of metric name → value.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement evaluate")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True)
    parser.add_argument("--data", required=True)
    args = parser.parse_args()
    results = evaluate(Path(args.model), Path(args.data))
    print(results)
