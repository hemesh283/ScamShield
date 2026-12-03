"""
ml.text_model.dataset — PyTorch Dataset and data loading utilities for the text model.

Owner: Member 1 (ML Lead – Data & Text Model)

TODO:
    - [ ] Implement ScamDataset.__getitem__ with tokenisation and label encoding
    - [ ] Implement load_splits to read CSV splits from data/processed/
    - [ ] Implement collate_fn for DataLoader batching
    - [ ] Handle class imbalance (oversampling or class weights)
    - [ ] Add language-specific augmentation (back-translation, paraphrase)
"""

from __future__ import annotations

from pathlib import Path
from typing import Any


class ScamDataset:
    """PyTorch-compatible dataset for scam message classification.

    Args:
        csv_path: Path to a labelled CSV file (see data/samples/sample_messages.csv for format).
        tokenizer: A Hugging Face PreTrainedTokenizer instance.
        max_length: Maximum token sequence length.
        augment: Whether to apply text augmentation (training only).
    """

    def __init__(
        self,
        csv_path: Path | str,
        tokenizer: Any,
        max_length: int = 128,
        augment: bool = False,
    ) -> None:
        raise NotImplementedError("TODO: implement ScamDataset.__init__")

    def __len__(self) -> int:
        """Return the number of samples in the dataset.

        Raises:
            NotImplementedError: Until implemented.
        """
        raise NotImplementedError("TODO: implement ScamDataset.__len__")

    def __getitem__(self, idx: int) -> dict[str, Any]:
        """Return a single tokenised sample with all label tensors.

        Args:
            idx: Sample index.

        Returns:
            Dictionary with keys: input_ids, attention_mask, token_type_ids,
            label_binary, label_type, label_tactics.

        Raises:
            NotImplementedError: Until implemented.
        """
        raise NotImplementedError("TODO: implement ScamDataset.__getitem__")


def load_splits(
    data_dir: Path | str,
    tokenizer: Any,
    max_length: int = 128,
) -> tuple[ScamDataset, ScamDataset, ScamDataset]:
    """Load train, validation and test splits from data/processed/.

    Args:
        data_dir: Path to the directory containing train.csv, val.csv, test.csv.
        tokenizer: Hugging Face tokenizer.
        max_length: Max token length.

    Returns:
        Tuple of (train_dataset, val_dataset, test_dataset).

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement load_splits")


def collate_fn(batch: list[dict[str, Any]]) -> dict[str, Any]:
    """Collate a list of samples into a padded batch.

    Args:
        batch: List of dicts returned by ScamDataset.__getitem__.

    Returns:
        Batched dictionary of tensors.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement collate_fn")
