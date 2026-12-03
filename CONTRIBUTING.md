# Contributing to Scam Shield

This guide covers everything you need to contribute: branch naming, day-to-day git workflow,
commit conventions, PR rules and the secrets policy.

---

## Branch Naming

```
<yourname>/<short-task-description>
```

Examples:
```
alice/text-model-dataset
bob/url-feature-extraction
carol/media-service-ocr
dave/whatsapp-bot-setup
```

- Use only lowercase letters, numbers and hyphens.
- Keep it short but descriptive (3–5 words max).
- Never work directly on `main`.

---

## Everyday Git Workflow

```bash
# 1. Make sure you are on main and up to date
git checkout main
git pull origin main

# 2. Create your feature branch
git checkout -b alice/text-model-dataset

# 3. Make changes, then stage specific files (never `git add .` blindly)
git add ml/text_model/dataset.py ml/text_model/config.yaml

# 4. Commit using Conventional Commits (see table below)
git commit -m "feat(text-model): add ScamDataset class with label mapping"

# 5. Push your branch
git push -u origin alice/text-model-dataset

# 6. Open a Pull Request on GitHub and fill in the template
# 7. Request a review from at least one other team member
# 8. After approval + CI green → squash and merge
# 9. Delete the remote branch after merge
```

### Keeping your branch up to date

```bash
# Rebase on top of main to avoid messy merge commits
git fetch origin
git rebase origin/main
# Resolve any conflicts, then:
git rebase --continue
git push --force-with-lease   # only safe because it's your own branch
```

---

## Conventional Commits

All commit messages must follow [Conventional Commits](https://www.conventionalcommits.org/).

| Type       | When to use                                      | Example                                           |
|------------|--------------------------------------------------|---------------------------------------------------|
| `feat`     | New feature or capability                        | `feat(api): add POST /check endpoint stub`        |
| `fix`      | Bug fix                                          | `fix(url-model): handle missing TLD gracefully`   |
| `docs`     | Documentation only                               | `docs(architecture): add ASCII pipeline diagram`  |
| `chore`    | Tooling, config, CI, deps (no code change)       | `chore: add black and ruff to pre-commit`         |
| `refactor` | Code change that is neither feat nor fix         | `refactor(fusion): extract score normalisation`   |
| `test`     | Adding or updating tests                         | `test(url-model): add test_entropy_feature`       |
| `perf`     | Performance improvement                          | `perf(text-model): switch to ONNX inference`      |
| `style`    | Formatting only (no logic change)                | `style: run black on ml/common`                   |
| `ci`       | CI/CD pipeline changes                           | `ci: add per-service pytest jobs`                 |
| `revert`   | Revert a previous commit                         | `revert: revert "feat(api): add stub routers"`    |

**Scope** (the part in parentheses) is optional but encouraged. Use the folder name or service
name: `api`, `ml-service`, `media-service`, `text-model`, `url-model`, `fusion`, `data`, `docs`,
`app`, `bot`.

**Breaking changes**: add `!` after the type, e.g. `feat(api)!: change /check response schema`.

---

## Pull Request Rules

1. **One approval required** — from a team member who does not own the files being changed.
2. **CI must be green** — both the pre-commit job and the relevant service test jobs must pass.
3. **Squash and merge** — always use "Squash and merge" to keep main history clean.
4. **No self-merges** — you cannot approve and merge your own PR.
5. **Keep PRs small** — aim for < 400 lines changed. Split large features into sequential PRs.
6. **Link an issue** — every PR should close at least one issue (`Closes #123`).
7. **Fill in the template** — do not leave the PR description blank.

### Review etiquette

- Leave actionable, specific comments (not vague "this looks wrong").
- Use `nit:` prefix for minor style suggestions that the author can ignore if they disagree.
- Approve once all blocking comments are resolved; do not silently re-review without notifying.
- Respond to review comments within 24 hours on a college project.

---

## Secrets Policy

### What counts as a secret

API keys, passwords, tokens, private keys, database URLs with credentials, Aadhaar/PAN numbers,
real phone numbers, any credential file (`.pem`, `.key`, `credentials*.json`).

### Rules

- **Never put a secret in any file that is committed to git**, including YAML, TOML, Python
  source, Jupyter notebooks, or test fixtures.
- All secrets go in `.env` (which is in `.gitignore`). Use `.env.example` for the key names with
  dummy values.
- Pre-commit hooks (gitleaks + detect-private-key) will block commits that look like secrets.
  Do not bypass them with `--no-verify`.

### If a secret is accidentally committed

1. **Rotate the key immediately** — before anything else. Treat the old key as compromised.
2. Tell the team in the group chat so nobody uses the old key.
3. Remove the secret from git history:
   ```bash
   # Option A: BFG Repo Cleaner (recommended for a college project)
   bfg --delete-files <file-with-secret>
   git reflog expire --expire=now --all && git gc --prune=now --aggressive
   git push --force

   # Option B: git filter-repo
   git filter-repo --path <file-with-secret> --invert-paths
   ```
4. Notify all team members to re-clone or force-pull.
5. If the key had access to external services (Google, database), check the audit logs for
   unauthorised use and report to the service provider if necessary.

---

## Code Style

- **Line length**: 100 characters (enforced by black and ruff).
- **Target**: Python 3.11.
- **Imports**: sorted by isort (ruff handles this).
- **Type hints**: required for all new functions; use `from __future__ import annotations` at the
  top of each file if needed.
- **Docstrings**: Google style. Every public function and class must have one.
- Run `pre-commit run --all-files` before opening a PR.
