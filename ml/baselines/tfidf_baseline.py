"""
ml.baselines.tfidf_baseline — TF-IDF + Logistic Regression baseline classifier.

Owner: Member 1 (ML Lead – Data & Text Model)

This baseline serves as the minimum bar that the fine-tuned MuRIL model must beat.
Expected binary F1 target: > 0.80 on the test set.

TODO:
    - [ ] Load train/test splits from data/processed/
    - [ ] Build sklearn Pipeline: TfidfVectorizer → LogisticRegression
    - [ ] Train on train split, evaluate on test split
    - [ ] Print precision, recall, F1 and false-alarm rate
    - [ ] Save model to ml/artifacts/baselines/tfidf_baseline.pkl
"""

from __future__ import annotations

from pathlib import Path
from typing import Any


def build_pipeline() -> Any:
    """Build a sklearn Pipeline with TF-IDF and Logistic Regression.

    Returns:
        Untrained sklearn Pipeline.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement build_pipeline")


def train_and_evaluate(data_dir: Path) -> dict[str, float]:
    """Train the TF-IDF baseline and return test-set metrics.

    Args:
        data_dir: Directory containing train.csv and test.csv.

    Returns:
        Dictionary with precision, recall, f1, false_alarm_rate.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement train_and_evaluate")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="data/processed")
    args = parser.parse_args()
    results = train_and_evaluate(Path(args.data))
    print(results)
