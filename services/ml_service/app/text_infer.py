"""
services.ml_service.app.text_infer — ONNX Runtime inference for the text model.

Owner: Member 1 (ML Lead – Data & Text Model)

Loads the exported ONNX model from ml/artifacts/text_model/model.onnx and runs
inference without loading PyTorch. This keeps the Docker image small and fast.

TODO:
    - [ ] Implement load_model (load ONNX session on startup, not per-request)
    - [ ] Implement load_tokenizer (load tokenizer from artifacts dir)
    - [ ] Implement predict (tokenise → run ONNX session → decode outputs)
    - [ ] Add model warmup on startup
    - [ ] Handle model-not-found gracefully with a clear error message
"""

from __future__ import annotations

from typing import Any

_session = None  # module-level ONNX session (lazy loaded)
_tokenizer = None  # module-level tokenizer (lazy loaded)


def load_model(model_path: str) -> None:
    """Load the ONNX inference session into the module-level cache.

    Args:
        model_path: Path to the .onnx model file.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError(
        "TODO: implement load_model (import onnxruntime here, not at top level)"
    )


def load_tokenizer(tokenizer_dir: str) -> None:
    """Load the Hugging Face tokenizer into the module-level cache.

    Args:
        tokenizer_dir: Directory containing tokenizer config and vocab files.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError(
        "TODO: implement load_tokenizer (import transformers here, not at top level)"
    )


def predict(text: str, language: str | None = None) -> dict[str, Any]:
    """Run inference on a single text string.

    Args:
        text: Normalised input text.
        language: Optional language hint.

    Returns:
        Dictionary with binary_prob, scam_type, scam_type_prob,
        tactics, tactics_probs.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement predict")
