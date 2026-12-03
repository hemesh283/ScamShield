"""
ml.text_model.export_onnx — Export the fine-tuned PyTorch model to ONNX format.

Owner: Member 1 (ML Lead – Data & Text Model)

The ONNX model is consumed by services/ml_service/app/text_infer.py via ONNX Runtime,
which avoids loading PyTorch in the inference service.

Usage:
    python ml/text_model/export_onnx.py --checkpoint ml/artifacts/text_model/best/ \
                                          --output ml/artifacts/text_model/model.onnx

TODO:
    - [ ] Load PyTorch checkpoint
    - [ ] Run torch.onnx.export with dynamic axes for batch and sequence length
    - [ ] Verify ONNX model with onnx.checker
    - [ ] Run a quick inference sanity-check with onnxruntime
    - [ ] Save tokenizer config alongside the ONNX file for the inference service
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


def export_to_onnx(checkpoint_path: Path, output_path: Path) -> None:
    """Export a saved ScamClassifier checkpoint to ONNX.

    Args:
        checkpoint_path: Directory containing the PyTorch checkpoint.
        output_path: Destination path for the .onnx file.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement export_to_onnx")


if __name__ == "__main__":
    args = parse_args()
    export_to_onnx(Path(args.checkpoint), Path(args.output))
