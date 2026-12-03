# Evaluation Plan — Scam Shield

Owner: Member 1 (ML Lead – Data & Text Model)

---

## 1. Goals

By the end of Month 3, the system must meet the following minimum performance targets on a held-out
test set that the model has never seen:

| Metric                              | Target     |
|-------------------------------------|------------|
| Binary F1 (scam vs. safe)           | ≥ 0.85     |
| False-alarm rate (safe → scam)      | ≤ 10 %     |
| Macro F1 across all scam types      | ≥ 0.70     |
| URL risk model AUC                  | ≥ 0.90     |
| End-to-end API latency (p95)        | ≤ 2 s      |
| User pilot task success rate        | ≥ 80 %     |

---

## 2. Dataset Splits

| Split      | Fraction | Size (target) | Use                                     |
|------------|----------|---------------|-----------------------------------------|
| Train      | 70 %     | 700 +         | Fine-tuning MuRIL                       |
| Validation | 15 %     | 150 +         | Hyperparameter tuning, early stopping   |
| Test       | 15 %     | 150 +         | Final one-time evaluation (held out)    |

Stratify splits by `label` and `scam_type` to ensure rare types appear in all splits.
The test set is locked in a separate file; no one looks at it until the final evaluation.

---

## 3. Metrics per Model

### 3.1 Text Model (MuRIL)

**Binary classification head**
- Precision, Recall, F1 for `scam` class
- False-alarm rate = FP / (FP + TN) (safe messages incorrectly labelled scam)
- Confusion matrix

**Scam type head (9-class)**
- Per-class Precision, Recall, F1
- Macro-averaged F1
- Confusion matrix (9 × 9)

**Tactics head (multi-label)**
- Per-label Precision, Recall, F1 for each of the 7 tactics
- Micro-averaged F1
- Hamming loss

### 3.2 URL Risk Model

- AUC-ROC
- Precision at k (k = 10, 50)
- False-positive rate on known-safe domains (Alexa top-1000)

### 3.3 Fusion Model

- Calibration curve (reliability diagram): are probabilities well-calibrated?
- Brier score
- Final binary F1 and false-alarm rate after fusion

---

## 4. Baselines

| Baseline               | Description                                     | Purpose                            |
|------------------------|-------------------------------------------------|------------------------------------|
| TF-IDF + Logistic Reg  | `ml/baselines/tfidf_baseline.py`                | Minimum bar; should be beaten      |
| LLM zero-shot          | `ml/baselines/llm_zero_shot.py` (GPT / Gemini) | Upper-bound reference              |
| Always-scam            | Predict scam for every input                    | Sanity check for imbalanced data   |
| Keyword blocklist      | Flag if any high-risk keyword is present        | Simple rules baseline              |

---

## 5. Latency Measurement

Measure end-to-end wall-clock time from HTTP request to response for the following input types:

| Input type | Test message               | Target (p95) |
|------------|----------------------------|--------------|
| Text       | 100-character SMS          | ≤ 500 ms     |
| URL        | Single URL                 | ≤ 1 s        |
| Image      | 400 × 200 px screenshot    | ≤ 2 s        |
| Audio      | 10-second clip             | ≤ 5 s        |

Measurement tool: `wrk` or `locust` with 10 concurrent users.

---

## 6. Language Coverage

Evaluate separately for:
- English
- Hindi (Devanagari script)
- Hinglish (Latin script)
- TBD regional language

Report F1 per language to identify gaps.

---

## 7. User Pilot

### Participants

- 20 volunteers (mix of age groups, tech literacy, urban/rural)
- Recruited through the team's network; consent form required

### Protocol

1. Participant receives a set of 10 messages (5 scam, 5 safe, anonymised).
2. They use the Scam Shield app to check each message.
3. We record: verdict shown, participant action (reported / ignored), time taken.

### Metrics

| Metric                         | Target |
|--------------------------------|--------|
| Task completion rate           | ≥ 80 % |
| User trust score (5-point Likert) | ≥ 4.0 |
| False alarm frustration events | ≤ 2 / 20 participants |
| "Explanation was helpful" %    | ≥ 70 % |

### Pilot Schedule

- Week 1 of Month 3: recruit participants, prepare test set
- Week 2: run pilot sessions (remote or in-person)
- Week 3: analyse feedback, fix top 3 issues
- Week 4: final evaluation and report write-up

---

## 8. Reporting

The final evaluation report will include:

1. Dataset statistics (class balance, language distribution)
2. Baseline results table
3. MuRIL fine-tuning learning curves
4. Per-scam-type F1 bar chart
5. Calibration curve for the fusion model
6. Latency distribution (box plot)
7. User pilot findings
8. Error analysis: 20 false positives and 20 false negatives, manual investigation

Format: Jupyter notebook in `ml/notebooks/` + exported PDF in `docs/`.
