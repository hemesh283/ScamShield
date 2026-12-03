"""
ml.common.metrics — Evaluation metric computations for Scam Shield models.

Owner: Member 1 (ML Lead – Data & Text Model)

TODO:
    - [ ] Implement binary_metrics (precision, recall, F1, false-alarm rate)
    - [ ] Implement multiclass_metrics (per-class and macro F1)
    - [ ] Implement multilabel_metrics (per-label F1, Hamming loss)
    - [ ] Implement calibration_metrics (Brier score, reliability diagram data)
    - [ ] Add latency_percentiles helper
"""

from __future__ import annotations

from typing import Any


def binary_metrics(y_true: list[int], y_pred: list[int], y_prob: list[float]) -> dict[str, float]:
    """Compute binary classification metrics.

    Args:
        y_true: Ground-truth labels (0 = safe, 1 = scam).
        y_pred: Predicted labels.
        y_prob: Predicted probabilities for the scam class.

    Returns:
        Dictionary with keys: precision, recall, f1, false_alarm_rate, auc_roc.

    Raises:
        NotImplementedError: Until this function is implemented.
    """
    raise NotImplementedError("TODO: implement binary_metrics")


def multiclass_metrics(
    y_true: list[int],
    y_pred: list[int],
    class_names: list[str],
) -> dict[str, Any]:
    """Compute per-class and macro-averaged F1 for scam type classification.

    Args:
        y_true: Ground-truth class indices.
        y_pred: Predicted class indices.
        class_names: Ordered list of class name strings.

    Returns:
        Dictionary with per-class metrics and 'macro_f1'.

    Raises:
        NotImplementedError: Until this function is implemented.
    """
    raise NotImplementedError("TODO: implement multiclass_metrics")


def multilabel_metrics(
    y_true: list[list[int]],
    y_pred: list[list[int]],
    label_names: list[str],
) -> dict[str, Any]:
    """Compute per-label F1 and Hamming loss for tactics multi-label head.

    Args:
        y_true: Ground-truth binary vectors, shape (N, num_labels).
        y_pred: Predicted binary vectors, shape (N, num_labels).
        label_names: Ordered list of tactic name strings.

    Returns:
        Dictionary with per-label metrics, 'micro_f1', and 'hamming_loss'.

    Raises:
        NotImplementedError: Until this function is implemented.
    """
    raise NotImplementedError("TODO: implement multilabel_metrics")


def calibration_metrics(y_true: list[int], y_prob: list[float]) -> dict[str, Any]:
    """Compute calibration quality metrics.

    Args:
        y_true: Ground-truth binary labels.
        y_prob: Predicted probabilities.

    Returns:
        Dictionary with 'brier_score' and 'reliability_diagram' data points.

    Raises:
        NotImplementedError: Until this function is implemented.
    """
    raise NotImplementedError("TODO: implement calibration_metrics")


def latency_percentiles(latencies_ms: list[float]) -> dict[str, float]:
    """Compute p50, p95 and p99 latency from a list of measurements.

    Args:
        latencies_ms: List of latency measurements in milliseconds.

    Returns:
        Dictionary with keys 'p50', 'p95', 'p99'.

    Raises:
        NotImplementedError: Until this function is implemented.
    """
    raise NotImplementedError("TODO: implement latency_percentiles")
