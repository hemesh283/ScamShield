# Architecture — Scam Shield

Owner: Member 4 (App, Bot & Integration)

---

## 1. Overview

Scam Shield is a microservices system with three backend services, a Flutter mobile app and a
WhatsApp bot. All services are containerised with Docker and orchestrated with Docker Compose (dev)
or a managed container platform (prod TBD).

```
                    User (Android app / WhatsApp)
                              |
                   HTTPS / WhatsApp Cloud API
                              |
                    +---------+---------+
                    |     API Gateway   |  :8000
                    |   (FastAPI)       |
                    +---------+---------+
                              |
              +---------------+---------------+
              |                               |
    +---------+---------+         +-----------+---------+
    |   ML Service      |  :8001  |  Media Service      | :8002
    |  (FastAPI)        |         |  (FastAPI)          |
    |  - text_infer.py  |         |  - ocr.py           |
    |  - url_infer.py   |         |  - stt.py           |
    +---------+---------+         |  - qr.py            |
              |                   +-----------+---------+
              |
    +---------+---------+
    |   PostgreSQL      |  :5432
    |   Redis           |  :6379
    +-------------------+
```

---

## 2. Request Flow

```
1. User submits content via mobile app or WhatsApp bot.

2. API Gateway (services/api):
   a. Validates request schema (Pydantic).
   b. InputRouter inspects content type (text / url / image / audio / qr).
   c. If image/audio/qr → calls Media Service to get extracted text.
   d. Extractor runs regex patterns to find links, phone numbers, UPI IDs, amounts.
   e. Calls ML Service for text classification and URL risk score.
   f. Rules engine applies hard-coded heuristics (e.g. regex for OTP requests).
   g. Fusion model combines all signals → verdict + risk_score.
   h. Explain module calls LLM to phrase a plain-language explanation
      (LLM receives verdict + reasons; it never re-decides the verdict).
   i. Returns structured JSON response.

3. User sees verdict, score, explanation and report buttons.
```

---

## 3. ML Pipeline Detail

```
Raw text (from any input type after pre-processing)
        |
        v
  +---------------------+
  |   Pre-processing    |
  |  - Normalise Unicode|
  |  - Transliterate    |
  |    Devanagari <> Lat|
  |  - Lowercase        |
  |  - Remove duplicates|
  +----------+----------+
             |
      +-------+-------+
      |               |
      v               v
+----------+     +----------+
| Text     |     | URL      |
| features |     | features |
| (tokens) |     | (domain, |
|          |     |  entropy,|
|          |     |  length, |
|          |     |  TLD,    |
|          |     |  WHOIS,  |
|          |     |  blocklist|
+----+-----+     +----+-----+
     |                |
     v                v
+----------+     +----------+
| MuRIL /  |     | XGBoost/ |
| IndicBERT|     | LightGBM |
| 3 heads: |     | risk     |
|  binary  |     | score    |
|  type    |     |          |
|  tactics |     |          |
+----+-----+     +----+-----+
     |                |
     +------+  +------+
            |  |
            v  v
        +----------+
        | Rules    |
        | Engine   |
        | (regex,  |
        | blocklist|
        | community|
        | reports) |
        +----+-----+
             |
             v
        +----------+
        | Fusion   |
        | Model    |
        | (LR /    |
        | stacking)|
        +----+-----+
             |
             v
        +----------+
        | LLM      |
        | Explainer|
        | (phrase  |
        |  reasons)|
        +----------+
```

---

## 4. Text Model Architecture

- **Base model**: `google/muril-base-cased` (Multilingual Representations for Indian Languages)
- **Three classification heads** (all share the [CLS] representation):
  1. **Binary head** — scam vs. safe (2 classes)
  2. **Type head** — scam type (9 classes; see `data/labeling/label_schema.json`)
  3. **Tactics head** — multi-label tactics (7 binary outputs)
- **Training**: fine-tuned on labelled Indian scam messages
- **Inference**: exported to ONNX for fast CPU inference in ml_service

---

## 5. URL Risk Model

- **Feature engineering** (see `ml/url_model/features.py`):
  - Domain age (WHOIS)
  - URL entropy (character-level)
  - URL length
  - TLD suspiciousness
  - Subdomain depth
  - IP-based domain flag
  - Google Safe Browsing lookup
  - In-house blocklist match
  - Levenshtein distance to known brand domains (e.g. "sbi" → phishing variants)
- **Model**: XGBoost or LightGBM classifier
- **Output**: risk probability 0–1

---

## 6. Fusion Model

- **Inputs**: text model probability, URL risk score, rules engine flags, community report count
- **Model**: Logistic Regression (simple, interpretable) or stacked ensemble
- **Output**: calibrated risk probability → risk_score (0–100) + verdict threshold:
  - 0–30: safe
  - 31–60: suspicious
  - 61–100: scam

---

## 7. Media Pre-processing

| Input type | Tool                             | Output        |
|------------|----------------------------------|---------------|
| Image/screenshot | PaddleOCR               | Extracted text|
| Audio clip | Whisper / IndicConformer         | Transcript    |
| QR code    | pyzbar                           | Decoded URL   |
| Plain text | (passthrough)                    | Text          |
| URL        | (passthrough)                    | URL string    |

---

## 8. Deployment Notes (dev)

- All services run in Docker containers on the developer's machine.
- `docker compose up --build` starts all five containers.
- Environment variables are loaded from `.env` (copied from `.env.example`).
- No external services are required for the health check to pass (ML models are loaded lazily).
- Production deployment target: TBD (GCP Cloud Run / Railway / self-hosted VPS).

---

## 9. Data Flow & Privacy

- Messages are **hashed (SHA-256)** before being stored in PostgreSQL.
- Raw message content is **never persisted** to the database.
- Phone numbers, names and Aadhaar numbers in incoming messages are detected and redacted in logs.
- All communication between services is over the internal Docker network (not exposed externally).
