# Data Labeling Guide — Scam Shield

Owner: Member 1 (ML Lead – Data & Text Model)

---

## 1. Purpose

This guide defines how to label raw SMS/WhatsApp messages for training the Scam Shield text
classifier. Follow it exactly to ensure inter-annotator agreement and reproducible results.

---

## 2. Label Taxonomy

See `data/labeling/label_schema.json` for the machine-readable version.

### 2.1 Primary Label

| Label  | Definition                                                             |
|--------|------------------------------------------------------------------------|
| `scam` | The message is attempting to defraud, deceive or harm the recipient.   |
| `safe` | The message is legitimate (OTP from real bank, delivery notification from known service, personal message, etc.). |

**When in doubt, label `suspicious` during review** and flag for a second opinion. `suspicious` is
only used as a model output verdict, not as a training label.

### 2.2 Scam Type (label `scam_type`)

| scam_type         | Definition                                                                 |
|-------------------|----------------------------------------------------------------------------|
| `kyc_aadhaar`     | Message claims KYC / Aadhaar / PAN / account update is required urgently. |
| `job`             | Fake job offer, work-from-home scheme, part-time earning promise.          |
| `investment`      | Ponzi scheme, guaranteed returns, stock tip, crypto investment trap.       |
| `digital_arrest`  | Impersonation of CBI / police; "digital arrest" threat.                    |
| `lottery`         | Fake prize, lucky draw, government scheme winning notification.             |
| `bill`            | Fake electricity / gas / telecom bill or disconnection notice.              |
| `parcel`          | Fake customs / courier parcel held notice; asks for fee payment.           |
| `other`           | Scam that does not fit the above categories. Add a note in `notes` column. |
| `none`            | Use only when `label = safe`.                                               |

### 2.3 Tactics (multi-label; set any that apply)

| tactic            | Definition                                                               |
|-------------------|--------------------------------------------------------------------------|
| `urgency`         | Creates artificial time pressure ("act now", "last chance", "today only").|
| `authority`       | Impersonates a government body, bank, police, or well-known company.     |
| `fear`            | Threatens arrest, account block, disconnection, legal action.            |
| `otp_request`     | Explicitly or implicitly asks for an OTP, PIN, or password.              |
| `payment_request` | Asks to pay money, provide card/UPI details, or transfer funds.          |
| `link_click`      | Contains a link and asks/pressures the recipient to click it.            |
| `secrecy`         | Asks the recipient to keep the conversation secret or not tell family.   |

---

## 3. Labeling Instructions

### Step 1 — Read the full message

Read the entire message before labeling. Do not decide from a single phrase.

### Step 2 — Decide the primary label

Ask: *"Is this message trying to defraud or deceive the recipient?"*

- **Yes clearly** → `scam`
- **Probably, but uncertain** → flag as `uncertain` in the `notes` column; a second annotator will
  decide
- **No** → `safe`

### Step 3 — Assign scam_type

Only if `label = scam`. Choose the single best-matching type. If two types apply equally, pick the
one that describes the **primary hook** (how the scam grabs attention first).

### Step 4 — Assign tactics

Check each tactic independently. A message can have zero or many tactics. Enter them as a
comma-separated list in the `tactics` column: e.g. `urgency,authority,link_click`.

### Step 5 — Anonymise the message

Before saving (see Section 4).

---

## 4. Anonymisation Rules

**All personal data must be removed before the message is committed to the repository.**

| Data type          | Replacement token     | Example                                   |
|--------------------|-----------------------|-------------------------------------------|
| Phone numbers      | `98XXXXXXXX`          | `9876543210` → `98XXXXXXXX`               |
| Aadhaar numbers    | `XXXX-XXXX-XXXX`      | `1234-5678-9012` → `XXXX-XXXX-XXXX`      |
| PAN numbers        | `ABXXXNNNNA`          | `ABCDE1234F` → `ABXXXNNNNA`              |
| Bank account numbers| `XXXXXXXXXX`         | `123456789012` → `XXXXXXXXXX`             |
| UPI IDs            | `name@bank`           | `rahul@sbi` → `name@bank`                |
| Real names         | `[NAME]`              | `Dear Rahul` → `Dear [NAME]`              |
| Real URLs          | Keep the structure but replace domain with `fake-<brand>.example.com` |
| Email addresses    | `user@example.com`    |                                           |

**Never commit a CSV or JSON file that contains real personal data, even accidentally.**

### Pre-commit check

The `detect-private-key` and gitleaks hooks in `.pre-commit-config.yaml` catch many patterns but
are not exhaustive. Always review manually before staging data files.

---

## 5. CSV Format

Columns in `data/samples/sample_messages.csv`:

| Column     | Type   | Required | Notes                                                |
|------------|--------|----------|------------------------------------------------------|
| `id`       | int    | yes      | Auto-incrementing unique row ID                      |
| `text`     | string | yes      | Anonymised message text                              |
| `language` | string | yes      | `en`, `hi`, `hinglish`, or regional language code   |
| `label`    | string | yes      | `scam` or `safe`                                     |
| `scam_type`| string | yes      | From taxonomy above; `none` if safe                  |
| `tactics`  | string | yes      | Comma-separated list; empty string if none / safe    |
| `source`   | string | yes      | `synthetic`, `public_dataset`, `volunteer`, `scraped`|

---

## 6. Quality Control

- **Target IAA (Inter-Annotator Agreement)**: Cohen's Kappa ≥ 0.75 on a 10 % sample.
- Every 50th row is double-annotated by a second team member. Disagreements are resolved by the
  ML lead.
- Monthly review of model predictions: messages with high prediction uncertainty (0.4–0.6 score)
  are added back to the annotation queue.

---

## 7. Data Storage

| Location               | What                              | Access            |
|------------------------|-----------------------------------|-------------------|
| `data/samples/`        | Small public sample (git-tracked) | Whole team        |
| `data/raw/`            | Raw downloads (git-ignored)       | ML Lead (Member 1)|
| `data/processed/`      | Cleaned splits (git-ignored)      | ML Lead (Member 1)|
| Google Drive (shared)  | Full labelled dataset (CSV, zip)  | Whole team        |
| Hugging Face Hub (private) | Tokenised dataset (Parquet)   | ML Lead           |
