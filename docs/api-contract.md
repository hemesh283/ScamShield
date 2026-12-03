# API Contract — Scam Shield

Owner: Member 4 (App, Bot & Integration)

All services speak JSON over HTTP. Dates are ISO 8601. Errors follow RFC 7807 (Problem Details).

---

## 1. API Gateway — `services/api` (port 8000)

Base URL: `http://localhost:8000`

---

### GET /health

Returns service health status.

**Response 200**
```json
{
  "status": "ok",
  "service": "api"
}
```

---

### POST /check

Submit content for scam analysis.

**Request**
```
POST /check
Content-Type: application/json
```

```json
{
  "type": "text",
  "content": "Dear customer your KYC is expiring. Update now: http://fake-bank.example.com",
  "language": "en"
}
```

| Field      | Type   | Required | Values                          | Description                         |
|------------|--------|----------|---------------------------------|-------------------------------------|
| `type`     | string | yes      | `text`, `url`, `image`, `audio` | Type of content being submitted     |
| `content`  | string | yes      | —                               | The message text, URL, base64 image, or base64 audio |
| `language` | string | no       | `en`, `hi`, `hinglish`, auto-detect | Hint for the language; defaults to auto-detect |

**Response 200**
```json
{
  "verdict": "scam",
  "risk_score": 87,
  "scam_type": "kyc_aadhaar",
  "reasons": [
    "Contains a suspicious URL with a newly registered domain",
    "Urgency language: 'expiring', 'now'",
    "Impersonates a bank (authority tactic)"
  ],
  "explanation": "This message is very likely a scam. It is trying to steal your banking details by pretending your KYC needs urgent renewal. Do not click the link.",
  "actions": [
    {
      "label": "Report on Chakshu",
      "url": "https://sancharsaathi.gov.in/sfc/"
    },
    {
      "label": "Call 1930 Helpline",
      "url": "tel:1930"
    },
    {
      "label": "Report on cybercrime.gov.in",
      "url": "https://cybercrime.gov.in"
    }
  ]
}
```

| Field        | Type          | Description                                          |
|--------------|---------------|------------------------------------------------------|
| `verdict`    | string        | `scam`, `suspicious`, or `safe`                      |
| `risk_score` | integer       | 0–100; higher = more likely scam                     |
| `scam_type`  | string        | One of the types in `label_schema.json`; `none` if safe |
| `reasons`    | list[string]  | Evidence items used to reach the verdict             |
| `explanation`| string        | Plain-language explanation in the user's language    |
| `actions`    | list[object]  | Report / help links with `label` and `url`           |

**Error responses**

| Status | When                                      |
|--------|-------------------------------------------|
| 422    | Request body fails schema validation      |
| 501    | Endpoint not yet implemented (placeholder)|
| 500    | Unexpected server error                   |

**Error body (422)**
```json
{
  "detail": [
    {
      "loc": ["body", "type"],
      "msg": "value is not a valid enumeration member",
      "type": "type_error.enum"
    }
  ]
}
```

---

### POST /report

Submit a user report to Chakshu / 1930.

**Request**
```json
{
  "content_hash": "sha256:abc123...",
  "channel": "chakshu",
  "extra_notes": "Received from unknown number 98XXXXXXX1"
}
```

| Field          | Type   | Required | Description                                |
|----------------|--------|----------|--------------------------------------------|
| `content_hash` | string | yes      | SHA-256 hash of the original content       |
| `channel`      | string | yes      | `chakshu`, `1930`, or `cybercrime`         |
| `extra_notes`  | string | no       | Optional free-text from the user           |

**Response 202**
```json
{
  "status": "accepted",
  "message": "Your report has been queued for submission to Chakshu."
}
```

---

## 2. ML Service — `services/ml_service` (port 8001)

Base URL: `http://localhost:8001`

Internal service — called only by the API gateway. Not exposed publicly.

---

### GET /health

```json
{ "status": "ok", "service": "ml_service" }
```

---

### POST /predict/text

Run the text classification model.

**Request**
```json
{
  "text": "Congratulations! You won Rs 5,00,000. Call 98XXXXXXX1 to claim.",
  "language": "en"
}
```

**Response 200**
```json
{
  "binary_prob": 0.94,
  "scam_type": "lottery",
  "scam_type_prob": 0.89,
  "tactics": ["urgency", "authority", "payment_request"],
  "tactics_probs": {
    "urgency": 0.91,
    "authority": 0.76,
    "fear": 0.12,
    "otp_request": 0.03,
    "payment_request": 0.82,
    "link_click": 0.05,
    "secrecy": 0.04
  }
}
```

---

### POST /predict/url

Run the URL risk model.

**Request**
```json
{
  "url": "http://sbi-kyc-update.example-phish.com/login"
}
```

**Response 200**
```json
{
  "risk_prob": 0.97,
  "features": {
    "domain_age_days": 3,
    "entropy": 4.21,
    "url_length": 47,
    "tld": "com",
    "in_blocklist": false,
    "brand_distance": 2
  }
}
```

---

## 3. Media Service — `services/media_service` (port 8002)

Base URL: `http://localhost:8002`

Internal service — called only by the API gateway. Not exposed publicly.

---

### GET /health

```json
{ "status": "ok", "service": "media_service" }
```

---

### POST /ocr

Extract text from an image using PaddleOCR.

**Request**
```json
{
  "image_b64": "<base64-encoded PNG or JPEG>"
}
```

**Response 200**
```json
{
  "text": "Your KYC will expire soon. Click: http://fake-bank.example.com",
  "confidence": 0.93
}
```

---

### POST /stt

Transcribe an audio clip using Whisper / IndicConformer.

**Request**
```json
{
  "audio_b64": "<base64-encoded WAV or MP3>",
  "language": "hi"
}
```

**Response 200**
```json
{
  "transcript": "Aapka bank account band ho jayega. Abhi call karein.",
  "language_detected": "hi",
  "confidence": 0.88
}
```

---

### POST /qr

Decode a QR code from an image.

**Request**
```json
{
  "image_b64": "<base64-encoded PNG containing a QR code>"
}
```

**Response 200**
```json
{
  "decoded_text": "upi://pay?pa=scammer@fakeupi&pn=FAKE+MERCHANT&am=9999",
  "type": "upi_payment"
}
```
