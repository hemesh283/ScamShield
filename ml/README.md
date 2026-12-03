# ML Module — Scam Shield

This directory contains all machine-learning code: data loading, training, evaluation and
export scripts for the text model, URL model, fusion model and baselines.

## Ownership

| Subdirectory / file     | Owner                              |
|-------------------------|------------------------------------|
| `common/`               | Member 1 (ML Lead – Data & Text Model) |
| `text_model/`           | Member 1                           |
| `baselines/tfidf_baseline.py` | Member 1                     |
| `url_model/`            | Member 2 (Link & Risk Engine)      |
| `fusion/`               | Member 2                           |
| `baselines/llm_zero_shot.py` | Member 3 (Media & Explanation) |

## Setup

```bash
cd ml
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Directory Layout

```
ml/
|-- README.md
|-- requirements.txt          PyTorch, transformers, XGBoost, etc.
|-- common/                   Shared utilities (preprocessing, metrics)
|-- text_model/               MuRIL fine-tuning pipeline
|-- url_model/                XGBoost URL risk model
|-- fusion/                   Fusion / stacking model
|-- baselines/                TF-IDF and LLM zero-shot baselines
|-- notebooks/                Exploration notebooks (gitkeep; .gitignored for checkpoints)
|-- artifacts/                Saved model files (git-ignored)
`-- tests/                    Unit tests
```

## Running Tests

```bash
cd ml
pytest tests/ -v
```

## Training Workflow

1. Prepare data: `python common/preprocessing.py`
2. Train baselines: `python baselines/tfidf_baseline.py`
3. Fine-tune text model: `python text_model/train.py`
4. Evaluate text model: `python text_model/evaluate.py`
5. Export to ONNX: `python text_model/export_onnx.py`
6. Train URL model: `python url_model/train.py`
7. Train fusion model: `python fusion/train.py`
