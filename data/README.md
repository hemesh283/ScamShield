# Data — Scam Shield

Owner: Member 1 (ML Lead – Data & Text Model)

---

## Directory Layout

```
data/
|-- README.md                  This file
|-- raw/                       Raw, unprocessed data (git-ignored)
|-- processed/                 Cleaned, tokenised splits (git-ignored)
|-- samples/
|   `-- sample_messages.csv    10 synthetic example rows (git-tracked)
`-- labeling/
    `-- label_schema.json      Canonical label taxonomy (git-tracked)
```

## Data Governance

- Raw and processed data live **only** in `data/raw/` and `data/processed/`, which are
  git-ignored. Use Google Drive or DVC to share large files.
- **Never commit** real personal data (phone numbers, names, Aadhaar).
- Before any file is added to `data/samples/`, apply all anonymisation rules in
  `docs/data-labeling-guide.md`.
- The only CSV file tracked by git is `data/samples/sample_messages.csv`.

## CSV Columns

| Column     | Description                                           |
|------------|-------------------------------------------------------|
| `id`       | Unique integer row ID                                 |
| `text`     | Anonymised message text                               |
| `language` | `en`, `hi`, `hinglish`, or regional code             |
| `label`    | `scam` or `safe`                                      |
| `scam_type`| Scam category or `none`                               |
| `tactics`  | Comma-separated tactic list (empty string if none)    |
| `source`   | `synthetic`, `public_dataset`, `volunteer`, `scraped` |

## Adding New Data

1. Collect raw data → place in `data/raw/<dataset_name>/`.
2. Run anonymisation script (TBD).
3. Label using the guide in `docs/data-labeling-guide.md`.
4. Run quality-check script (TBD); ensure IAA ≥ 0.75 on sample.
5. Move cleaned CSV to `data/processed/`.
6. Update the dataset stats table in `docs/evaluation-plan.md`.
