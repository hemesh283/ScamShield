"""
ml.text_model.evaluate — Evaluation script for the fine-tuned text model.

Owner: Member 1 (ML Lead – Data & Text Model)

Usage:
    python ml/text_model/evaluate.py --checkpoint ml/artifacts/text_model/best/ \
                                      --split test

TODO:
    - [ ] Load checkpoint and tokeniser
    - [ ] Load test split
    - [ ] Run inference with batch processing
    - [ ] Compute all metrics using ml/common/metrics.py
    - [ ] Print results table and save to JSON / CSV
    - [ ] Generate confusion matrix PNG
    - [ ] Compute per-language breakdown
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments.

    Returns:
        Parsed argument namespace.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement parse_args")


def evaluate(checkpoint_path: Path, split: str = "test") -> dict[str, Any]:
    """Evaluate the model on a data split and return a metrics dictionary.

    Args:
        checkpoint_path: Path to the saved model checkpoint directory.
        split: One of 'train', 'val', 'test'.

    Returns:
        Dictionary of metric name → value.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement evaluate")


if __name__ == "__main__":
    args = parse_args()
    results = evaluate(Path(args.checkpoint), args.split)
    print(results)
