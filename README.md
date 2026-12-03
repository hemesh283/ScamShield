# Scam Shield

> AI-based multilingual scam detection for Indian users — analyse SMS, WhatsApp messages, links,
> screenshots, QR codes and call recordings in seconds and get a plain-language verdict.

![CI](https://github.com/<org>/scam-shield/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.11-blue)
![Status](https://img.shields.io/badge/status-WIP-yellow)

---

## Table of Contents

- [About](#about)
- [Features](#features)
- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [Repository Structure](#repository-structure)
- [Getting Started](#getting-started)
- [Ground Rules](#ground-rules)
- [Contributing](#contributing)
- [Team & Ownership](#team--ownership)
- [Roadmap](#roadmap)
- [Datasets & Ethics](#datasets--ethics)
- [Known Limitations](#known-limitations)
- [License](#license)
- [Acknowledgements](#acknowledgements)

---

## About

### The Problem

India records hundreds of thousands of cyber-fraud complaints every year. Victims lose money to
KYC-expiry SMSes, fake job WhatsApp messages, QR-code payment traps, "digital arrest" calls and
investment Ponzi schemes. Most users do not know how to verify a suspicious message quickly or where
to report it.

### What Scam Shield Does

A user shares a suspicious SMS, WhatsApp forward, screenshot, link, QR code or short call clip.
Within seconds Scam Shield returns:

| Output field    | Example value                          |
|-----------------|----------------------------------------|
| **Verdict**     | `scam` / `suspicious` / `safe`        |
| **Risk score**  | 0 – 100                                |
| **Scam type**   | `kyc_aadhaar`, `digital_arrest`, …    |
| **Reasons**     | List of evidence items                 |
| **Explanation** | Plain language in the user's language  |
| **Report**      | One-tap: Chakshu, 1930, cybercrime.gov.in |

### Who It Is For

- Everyday smartphone users (especially first-generation internet users in India)
- Family members who want to forward a "check this" message
- NGOs and government kiosks that assist senior citizens

### Project Status

Work-in-progress college project (3-month timeline). The repository is fully scaffolded; model
training, service integration and app development are in progress.

---

## Features

- **Multi-modal input** — text, URL, image (OCR), audio (STT), QR code
- **Multilingual** — English, Hindi/Hinglish, one regional language (TBD)
- **Three-layer detection** — text classifier + URL risk engine + hand-crafted rules
- **Fusion model** — combines all signals into a single calibrated risk score
- **LLM explanation** — the LLM only phrases the reasons; it never decides the verdict
- **One-tap reporting** — deep links to Chakshu (Sanchar Saathi), 1930 helpline, cybercrime.gov.in
- **WhatsApp bot** — users can forward messages directly to the bot number
- **Privacy-first** — no raw personal data stored; messages are hashed before logging

---

## Architecture

### Pipeline (ASCII)

```
Input (SMS / WhatsApp / Screenshot / Link / QR code / Audio clip)
        |
        v
  +---------------------+
  |    Input Router     |  plain code — routes by MIME type / content type
  +----------+----------+
             |
             v
  +--------------------------------------------+
  |              Pre-processing                 |
  |  OCR (PaddleOCR)   |  STT (Whisper /       |
  |  QR decode (pyzbar)|  IndicConformer)       |
  |  Extract: links, phone numbers, UPI IDs,   |
  |           amounts, keywords                 |
  +------------------+---------+---------------+
                     |         |
        +------------+    +----+----------+
        |                 |               |
        v                 v               v
+---------------+  +-------------+  +----------+
|  Text Model   |  |  URL Model  |  |  Rules + |
|  (MuRIL /     |  |  XGBoost /  |  |  Community|
|  IndicBERT)   |  |  LightGBM + |  |  Reports  |
|  3 heads:     |  |  blocklists |  |           |
|  scam/safe    |  |             |  |           |
|  scam_type    |  |             |  |           |
|  tactics      |  |             |  |           |
+------+--------+  +------+------+  +-----+----+
       |                  |               |
       +------------------+---------------+
                          |
                          v
                 +------------------+
                 |  Fusion Model    |
                 |  (Logistic Reg / |
                 |   Stacking)      |
                 +--------+---------+
                          |
                          v
                 +------------------+
                 |  LLM Explainer   |  <-- phrases reasons only, never decides
                 +--------+---------+
                          |
                          v
        +--------------------------------------+
        |  Response: verdict + score +         |
        |  scam_type + reasons +               |
        |  explanation (user's language) +     |
        |  report action links                 |
        +--------------------------------------+
```

### Services & Ports

| Service         | Port | Responsibility                                      |
|-----------------|------|-----------------------------------------------------|
| `api`           | 8000 | Gateway: routing, auth, request/response schemas    |
| `ml_service`    | 8001 | Text & URL inference (ONNX / XGBoost)               |
| `media_service` | 8002 | OCR, speech-to-text, QR decoding                   |
| `postgres`      | 5432 | Persistent storage (reports, hashed messages)       |
| `redis`         | 6379 | Caching, rate limiting                              |

---

## Tech Stack

| Layer            | Technology                                           |
|------------------|------------------------------------------------------|
| Language         | Python 3.11                                          |
| DL framework     | PyTorch + Hugging Face Transformers                  |
| Text model       | MuRIL (`google/muril-base-cased`) / IndicBERT        |
| URL model        | XGBoost / LightGBM + hand-crafted features           |
| Fusion           | scikit-learn (Logistic Regression / stacking)        |
| Inference        | ONNX Runtime                                         |
| OCR              | PaddleOCR                                            |
| STT              | OpenAI Whisper / AI4Bharat IndicConformer            |
| QR decoding      | pyzbar                                               |
| API framework    | FastAPI + Uvicorn                                    |
| Database         | PostgreSQL                                           |
| Cache            | Redis                                                |
| Container        | Docker + Docker Compose                              |
| Mobile app       | Flutter (Android)                                    |
| Bot channel      | WhatsApp Cloud API                                   |
| CI               | GitHub Actions                                       |
| Linting/format   | Ruff + Black                                         |
| Secret scanning  | Gitleaks + detect-private-key                        |

---

## Repository Structure

```
scam-shield/
|-- README.md                        This file
|-- CONTRIBUTING.md                  Branch naming, git workflow, PR rules
|-- CLAUDE.md                        Rules for Claude Code sessions
|-- .gitignore
|-- .gitattributes
|-- .env.example                     Copy to .env; never commit .env
|-- .pre-commit-config.yaml          Gitleaks, ruff, black, large-file check
|-- pyproject.toml                   Ruff + black + pytest config
|-- docker-compose.yml               All five services
|
|-- .github/
|   |-- CODEOWNERS                   Folder → GitHub username mapping (fill in)
|   |-- pull_request_template.md     Standard PR checklist
|   |-- ISSUE_TEMPLATE/
|   |   |-- bug_report.md
|   |   `-- task.md
|   `-- workflows/ci.yml             Pre-commit + per-service pytest
|
|-- docs/
|   |-- architecture.md              Full design doc with ASCII diagrams
|   |-- api-contract.md              REST endpoints for all three services
|   |-- data-labeling-guide.md       Label definitions + anonymisation rules
|   |-- evaluation-plan.md           Metrics, benchmarks, user pilot plan
|   `-- meeting-notes/               Drop .md notes here (gitkeep)
|
|-- data/
|   |-- README.md                    Data governance + usage guide
|   |-- raw/                         Raw downloads (git-ignored)
|   |-- processed/                   Cleaned splits (git-ignored)
|   |-- samples/sample_messages.csv  10 synthetic example rows
|   `-- labeling/label_schema.json   Canonical label taxonomy
|
|-- ml/
|   |-- README.md                    ML module overview
|   |-- requirements.txt             PyTorch, transformers, XGBoost, etc.
|   |-- common/                      Shared preprocessing + metrics
|   |-- text_model/                  MuRIL fine-tuning pipeline
|   |-- url_model/                   XGBoost URL risk model
|   |-- fusion/                      Fusion / stacking model
|   |-- baselines/                   TF-IDF baseline + LLM zero-shot
|   |-- notebooks/                   Exploration notebooks (gitkeep)
|   |-- artifacts/                   Model weights (git-ignored, gitkeep)
|   `-- tests/                       ML unit tests
|
|-- services/
|   |-- api/                         Gateway API (port 8000)
|   |-- ml_service/                  Inference service (port 8001)
|   `-- media_service/               OCR / STT / QR service (port 8002)
|
|-- apps/
|   |-- mobile/                      Flutter Android app (scaffold TBD)
|   `-- whatsapp_bot/                WhatsApp Cloud API bot
|
`-- scripts/
    |-- setup_dev.sh                 Dev environment setup (Linux/macOS)
    `-- setup_dev.ps1                Dev environment setup (Windows)
```

---

## Getting Started

### Prerequisites

- Python 3.11+
- Docker Desktop (or Docker Engine + Compose plugin)
- Git

### Clone

```bash
git clone https://github.com/<org>/scam-shield.git
cd scam-shield
```

### Setup (creates `.venv`, installs dev tools, copies `.env.example`)

**Linux / macOS**
```bash
bash scripts/setup_dev.sh
```

**Windows (PowerShell)**
```powershell
.\scripts\setup_dev.ps1
```

### Configure environment

```bash
cp .env.example .env   # already done by the setup script if .env did not exist
# Edit .env and fill in real values (never commit this file)
```

### Start all services

```bash
docker compose up --build
```

| URL                              | What it is            |
|----------------------------------|-----------------------|
| http://localhost:8000/health     | API gateway health    |
| http://localhost:8000/docs       | Swagger UI            |
| http://localhost:8001/health     | ML service health     |
| http://localhost:8002/health     | Media service health  |

### Run tests

```bash
# API service
cd services/api && pytest

# ML service
cd services/ml_service && pytest

# Media service
cd services/media_service && pytest

# ML unit tests
cd ml && pytest
```

---

## Ground Rules

Everyone on the team agrees to these ten rules. Violating them can compromise the project, the users,
or real people's data.

1. **Never commit secrets.** No API keys, passwords, tokens or credentials in any file. Use `.env`
   (which is git-ignored).
2. **Nobody pushes to `main` directly.** All changes go through a pull request with at least one
   approval from another team member.
3. **Own your branch.** Work on `<yourname>/<task>` branches. Do not push to a team-mate's branch
   without asking.
4. **PR + 1 approval + CI green before merge.** Squash-and-merge only. No self-merges.
5. **No data or model weights in git.** `data/raw/`, `data/processed/`, `ml/artifacts/` are
   git-ignored. Use Google Drive / DVC / Hugging Face Hub for large files.
6. **Anonymise personal data.** Never store real phone numbers, names or Aadhaar numbers. Replace
   with tokens. See `docs/data-labeling-guide.md`.
7. **Pre-commit hooks are mandatory.** Run `pre-commit install` once after cloning. The setup
   script does this for you.
8. **Stay in your lane.** Respect the ownership table. If you need to touch another member's file,
   open a PR and tag them as reviewer.
9. **The folder structure is fixed.** Do not rename or add top-level folders without a team decision
   recorded in meeting notes.
10. **Report leaks immediately.** If a secret is accidentally committed, rotate it *first*, then
    tell the team. See `CONTRIBUTING.md` for the full procedure.

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for the full guide: branch naming, git workflow, Conventional
Commits table, PR review rules and secrets policy.

---

## Team & Ownership

| # | Name              | Role                       | Main areas                                             |
|---|-------------------|----------------------------|--------------------------------------------------------|
| 1 | Member 1 (TBD)    | ML Lead – Data & Text Model| `data/`, `ml/common/`, `ml/text_model/`, `ml/baselines/tfidf_baseline.py`, `services/ml_service/app/text_infer.py`, `docs/data-labeling-guide.md`, `docs/evaluation-plan.md` |
| 2 | Member 2 (TBD)    | Link & Risk Engine         | `ml/url_model/`, `ml/fusion/`, `services/ml_service/` (except `text_infer.py`), `services/api/app/core/{extractors,rules,fusion}.py`, `services/api/app/db/` |
| 3 | Member 3 (TBD)    | Media & Explanation        | `services/media_service/`, `services/api/app/core/explain.py`, `ml/baselines/llm_zero_shot.py` |
| 4 | Member 4 (TBD)    | App, Bot & Integration     | `apps/`, `services/api/` (main, config, schemas, routers, `core/input_router.py`), `docker-compose.yml`, `.github/`, `scripts/`, `docs/architecture.md`, `docs/api-contract.md` |

---

## Roadmap

### Month 1 — Foundations
- Collect and label 1 000+ training samples (Member 1)
- TF-IDF baseline achieving > 80 % accuracy (Member 1)
- LLM zero-shot baseline for comparison (Member 3)
- URL feature extraction + XGBoost skeleton (Member 2)
- FastAPI service skeletons with health checks (Member 4)
- Docker Compose stack running end-to-end (Member 4)
- Flutter project skeleton + WhatsApp bot stub (Member 4)

### Month 2 — Core Models
- Fine-tune MuRIL on labelled dataset (Member 1)
- Export text model to ONNX for fast inference (Member 1)
- Train URL risk model; integrate blocklist API (Member 2)
- Train fusion model on combined signals (Member 2)
- OCR + QR + STT pipelines live in media_service (Member 3)
- LLM explanation endpoint wired up (Member 3)
- End-to-end flow: submit image → verdict in app (Member 4)

### Month 3 — Polish & Evaluation
- Add third language support (team decision on language)
- Full evaluation on held-out test set (Member 1 + 2)
- User pilot with 20 volunteers (all members)
- Fix top issues from pilot feedback
- Final report and demo video

---

## Datasets & Ethics

- Training data is sourced from public scam databases, synthetic generation and voluntary
  contributions. No private messages from real users are used without explicit consent.
- All phone numbers, names and account numbers in training data are anonymised before storage.
- The model predicts scam/safe on **message patterns**, not on the identity of the sender.
- False positives (safe messages flagged as scam) are tracked and minimised via the user pilot.
- See `docs/data-labeling-guide.md` for the full data governance policy.

---

## Known Limitations

- **No live call capture on Android** — users must share a saved audio file; real-time interception
  of phone calls is not possible without deep OS integration.
- **Limited languages** — currently English, Hindi/Hinglish and one TBD regional language. Accuracy
  degrades for other languages.
- **Scam scripts evolve** — new scam variants not in the training set may be missed until the model
  is retrained.
- **URL model requires domain features** — very new domains with no WHOIS data may score poorly.
- **LLM explanation cost** — using a cloud LLM adds latency and cost; Ollama (local) is provided as
  a fallback.

---

## License

TBD — to be decided by the team before public release. All contributions are considered proprietary
until a licence is chosen.

---

## Acknowledgements

- [AI4Bharat](https://ai4bharat.org/) for IndicBERT / IndicConformer
- [Google Research](https://github.com/google-research/bert/tree/master/multilingual) for MuRIL
- [Sanchar Saathi / Chakshu](https://sancharsaathi.gov.in/sfc/) — Government of India's fraud
  reporting portal
- [Cyber Crime Portal](https://cybercrime.gov.in/) — Ministry of Home Affairs
- Hugging Face, FastAPI, PaddleOCR, OpenAI Whisper and all other open-source projects used here
