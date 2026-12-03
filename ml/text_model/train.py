"""
ml.text_model.train — Training script for the multi-head MuRIL classifier.

Owner: Member 1 (ML Lead – Data & Text Model)

Usage:
    python ml/text_model/train.py --config ml/text_model/config.yaml

TODO:
    - [ ] Load config from config.yaml
    - [ ] Load train/val splits via dataset.load_splits
    - [ ] Instantiate ScamClassifier and move to device
    - [ ] Set up AdamW optimiser with warmup scheduler
    - [ ] Implement training loop with gradient accumulation
    - [ ] Log metrics per epoch (loss, F1) using Hugging Face evaluate or wandb
    - [ ] Save best checkpoint to ml/artifacts/text_model/
    - [ ] Add early stopping
"""

from __future__ import annotations

import argparse
from pathlib import Path


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments.

    Returns:
        Parsed argument namespace.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement parse_args")


def train(config_path: Path) -> None:
    """Run the full training pipeline.

    Args:
        config_path: Path to config.yaml.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement train")


if __name__ == "__main__":
    args = parse_args()
    train(Path(args.config))
