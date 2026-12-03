"""
services.api.app.core.explain — LLM-based explanation generator.

Owner: Member 3 (Media & Explanation)

IMPORTANT: The LLM only phrases the reasons; it NEVER re-decides the verdict.
The verdict and risk_score are determined by the fusion model and are passed
to the LLM as fixed facts. The LLM's job is to write a plain-language
explanation in the user's language.

TODO:
    - [ ] Implement build_explanation_prompt (include verdict, scam_type, reasons)
    - [ ] Implement call_llm (supports openai, anthropic, ollama providers)
    - [ ] Implement generate_explanation (main entry point)
    - [ ] Support multilingual output (Hindi, Hinglish, regional language)
    - [ ] Add prompt guardrails: system message prevents the LLM from changing verdict
    - [ ] Add a fast fallback: template-based explanation if LLM is unavailable
    - [ ] Log LLM latency and cost
"""

from __future__ import annotations

SYSTEM_PROMPT_TEMPLATE = (
    "You are a fraud awareness assistant helping Indian mobile users understand a scam verdict. "
    "The verdict has already been decided by a machine learning model. "
    "Your ONLY job is to explain the verdict in simple, clear language in {language}. "
    "Do NOT change the verdict. Do NOT add new reasons not provided. "
    "Keep the explanation under 60 words."
)


def build_explanation_prompt(
    verdict: str,
    risk_score: int,
    scam_type: str,
    reasons: list[str],
    language: str = "en",
) -> str:
    """Build the user prompt for the explanation LLM call.

    Args:
        verdict: 'scam', 'suspicious', or 'safe'.
        risk_score: 0–100 risk score from the fusion model.
        scam_type: Predicted scam type string.
        reasons: List of evidence strings from the fusion step.
        language: Target language for the explanation.

    Returns:
        Formatted prompt string.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement build_explanation_prompt")


def generate_explanation(
    verdict: str,
    risk_score: int,
    scam_type: str,
    reasons: list[str],
    language: str = "en",
) -> str:
    """Generate a plain-language explanation using the configured LLM.

    If the LLM is unavailable, falls back to a template-based explanation.

    Args:
        verdict: 'scam', 'suspicious', or 'safe'.
        risk_score: 0–100 risk score.
        scam_type: Predicted scam type.
        reasons: Evidence list from the fusion model.
        language: Target language ('en', 'hi', 'hinglish').

    Returns:
        Plain-language explanation string.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement generate_explanation")
