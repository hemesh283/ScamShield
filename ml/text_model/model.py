"""
ml.text_model.model — Multi-head MuRIL model definition.

Owner: Member 1 (ML Lead – Data & Text Model)

Architecture:
    Backbone: google/muril-base-cased (or IndicBERT)
    Head 1 (binary_head):  Linear(hidden, 2)      — scam vs. safe
    Head 2 (type_head):    Linear(hidden, 9)      — scam type
    Head 3 (tactics_head): Linear(hidden, 7)      — multi-label tactics (sigmoid)

TODO:
    - [ ] Implement ScamClassifier.__init__ (load backbone, attach three heads)
    - [ ] Implement forward() with joint loss computation
    - [ ] Implement predict() for inference (returns probabilities, not logits)
    - [ ] Add dropout regularisation between backbone and heads
    - [ ] Optionally freeze lower transformer layers for first N epochs
"""

from __future__ import annotations

from typing import Any


class ScamClassifier:
    """Multi-head classifier built on top of MuRIL / IndicBERT.

    Args:
        model_name: Hugging Face model identifier (e.g. 'google/muril-base-cased').
        num_binary_labels: 2 (scam / safe).
        num_type_labels: Number of scam type classes (default 9).
        num_tactics_labels: Number of tactics (default 7).
        dropout: Dropout probability applied before each head.
    """

    def __init__(
        self,
        model_name: str = "google/muril-base-cased",
        num_binary_labels: int = 2,
        num_type_labels: int = 9,
        num_tactics_labels: int = 7,
        dropout: float = 0.1,
    ) -> None:
        raise NotImplementedError("TODO: implement ScamClassifier.__init__")

    def forward(
        self,
        input_ids: Any,
        attention_mask: Any,
        token_type_ids: Any | None = None,
        labels_binary: Any | None = None,
        labels_type: Any | None = None,
        labels_tactics: Any | None = None,
    ) -> dict[str, Any]:
        """Forward pass through the model.

        When label tensors are provided, also computes weighted joint loss.

        Args:
            input_ids: Token ID tensor, shape (batch, seq_len).
            attention_mask: Attention mask tensor.
            token_type_ids: Optional token type IDs.
            labels_binary: Binary label tensor (batch,).
            labels_type: Type label tensor (batch,).
            labels_tactics: Multi-label tensor (batch, num_tactics).

        Returns:
            Dictionary with optional 'loss' and logit tensors for each head.

        Raises:
            NotImplementedError: Until implemented.
        """
        raise NotImplementedError("TODO: implement ScamClassifier.forward")

    def predict(
        self, texts: list[str], tokenizer: Any, device: str = "cpu"
    ) -> list[dict[str, Any]]:
        """Run inference on a list of raw texts.

        Args:
            texts: List of raw message strings.
            tokenizer: Hugging Face tokenizer.
            device: 'cpu' or 'cuda'.

        Returns:
            List of dicts with keys: binary_prob, scam_type, scam_type_prob, tactics, tactics_probs.

        Raises:
            NotImplementedError: Until implemented.
        """
        raise NotImplementedError("TODO: implement ScamClassifier.predict")
