"""
ml.url_model.train — Training script for the XGBoost / LightGBM URL risk model.

Owner: Member 2 (Link & Risk Engine)

TODO:
    - [ ] Load labelled URL dataset (CSV with url, label columns)
    - [ ] Run extract_all_features on each URL
    - [ ] Split into train / val / test
    - [ ] Train XGBoostClassifier (and optionally LightGBM)
    - [ ] Tune hyperparameters with Optuna or sklearn GridSearchCV
    - [ ] Save the trained model to ml/artifacts/url_model/
    - [ ] Log feature importances
"""

from __future__ import annotations

from pathlib import Path


def train(data_path: Path, output_dir: Path) -> None:
    """Train the URL risk model.

    Args:
        data_path: Path to the labelled URL CSV.
        output_dir: Directory to save the trained model and artefacts.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement train")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True)
    parser.add_argument("--output", default="ml/artifacts/url_model")
    args = parser.parse_args()
    train(Path(args.data), Path(args.output))
