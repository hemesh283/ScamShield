"""
ml.text_model — MuRIL/IndicBERT fine-tuning pipeline for Scam Shield.

Owner: Member 1 (ML Lead – Data & Text Model)

The text model uses google/muril-base-cased as the backbone with three
classification heads:
  1. binary_head   — scam (1) vs. safe (0)
  2. type_head     — 9-class scam type
  3. tactics_head  — 7-label multi-label tactics
"""
