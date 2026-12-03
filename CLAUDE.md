# Claude Code — Session Rules for Scam Shield

These rules apply to every Claude Code session in this repository. Read them before making any
changes.

---

## Mandatory Rules

1. **Never commit or print secrets.**
   Do not output, suggest committing, or write to any file: API keys, tokens, passwords, private
   keys or any credential. If you need to reference a secret, use the environment variable name
   from `.env.example` only (e.g. `LLM_API_KEY`, never the value).

2. **Never push to `main`.**
   Do not run `git push origin main` or any variant. All changes go through a PR. If asked to
   push, push to the current feature branch only.

3. **Work only on the current feature branch.**
   Before making changes, confirm which branch is checked out (`git branch --show-current`). Never
   switch branches without being asked.

4. **Keep the fixed folder structure.**
   Do not create new top-level folders or rename existing ones. The structure in `README.md` is
   canonical. If a task seems to require a new location, ask the user first.

5. **Respect ownership.**
   Each folder and file has an assigned owner (see `README.md` → Team & Ownership). Do not modify
   another member's files unless the user explicitly asks and understands the cross-ownership
   implication.

6. **Follow Conventional Commits.**
   All suggested commit messages must follow the format in `CONTRIBUTING.md`. Use the correct type
   (`feat`, `fix`, `chore`, etc.) and an appropriate scope.

7. **Run tests before suggesting a PR.**
   Before telling the user a feature is ready to merge, run the relevant test command and confirm
   it passes. Do not suggest opening a PR if tests are failing.

8. **Never commit data or model weights.**
   Do not stage or commit any file in `data/raw/`, `data/processed/`, `ml/artifacts/`, or any
   file matching `*.pt`, `*.bin`, `*.onnx`, `*.safetensors`, `*.ckpt`, `*.csv` (outside
   `data/samples/`), `*.parquet`, `*.jsonl`.

---

## Helpful Context

- API gateway: `services/api/` (port 8000)
- ML inference service: `services/ml_service/` (port 8001)
- Media processing service: `services/media_service/` (port 8002)
- Label taxonomy: `data/labeling/label_schema.json`
- Text model config: `ml/text_model/config.yaml`
- API request/response schemas: `services/api/app/schemas.py`
- Full API contract: `docs/api-contract.md`

## Dev Commands

```bash
# Start all services
docker compose up --build

# Run API tests
cd services/api && pytest

# Run pre-commit on all files
pre-commit run --all-files

# Compile-check all Python
python -m compileall -q .
```
