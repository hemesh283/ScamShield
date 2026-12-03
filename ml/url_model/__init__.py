"""
ml.url_model — URL risk scoring model for Scam Shield.

Owner: Member 2 (Link & Risk Engine)

The URL model uses hand-crafted features (entropy, domain age, TLD, blocklist
membership, Levenshtein distance to known brands) fed into an XGBoost or
LightGBM classifier.
"""
