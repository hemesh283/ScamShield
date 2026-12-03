"""
ml.baselines.llm_zero_shot — LLM zero-shot scam detection baseline.

Owner: Member 3 (Media & Explanation)

Uses a large language model (OpenAI GPT-4o, Google Gemini or Ollama local model)
in zero-shot mode to classify messages as scam/safe. This provides an upper-bound
reference to compare against the fine-tuned MuRIL model.

IMPORTANT: This baseline makes external API calls. Set LLM_PROVIDER and LLM_API_KEY
in .env before running.

TODO:
    - [ ] Implement build_prompt (zero-shot classification prompt in English)
    - [ ] Implement call_llm (supports openai, anthropic, ollama providers)
    - [ ] Implement parse_response (extract verdict + reason from LLM output)
    - [ ] Implement run_zero_shot (batch evaluation on test set)
    - [ ] Handle rate limits and retries gracefully
    - [ ] Save results to ml/artifacts/baselines/llm_zero_shot_results.json
"""

from __future__ import annotations

from typing import Any

SYSTEM_PROMPT = """You are a scam detection expert for Indian mobile users.
You will be given a message in English, Hindi or Hinglish.
Respond ONLY with a JSON object with these fields:
  - "verdict": "scam" or "safe"
  - "scam_type": one of [kyc_aadhaar, job, investment, digital_arrest, lottery, bill, parcel, other, none]
  - "reason": one sentence explaining the verdict
Do not add any text outside the JSON."""


def build_prompt(message: str, language: str = "en") -> str:
    """Build a zero-shot classification prompt for the given message.

    Args:
        message: Raw message text to classify.
        language: Language hint ('en', 'hi', 'hinglish').

    Returns:
        Formatted prompt string.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement build_prompt")


def call_llm(prompt: str, provider: str = "ollama", model: str = "llama3") -> str:
    """Call the configured LLM and return the raw text response.

    Args:
        prompt: The user prompt to send.
        provider: LLM provider name ('openai', 'anthropic', 'ollama').
        model: Model identifier.

    Returns:
        Raw string response from the LLM.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement call_llm")


def parse_response(response: str) -> dict[str, str]:
    """Parse the LLM JSON response into a structured dict.

    Args:
        response: Raw LLM output string.

    Returns:
        Dictionary with 'verdict', 'scam_type' and 'reason'.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement parse_response")


def run_zero_shot(test_csv_path: str, provider: str = "ollama") -> list[dict[str, Any]]:
    """Run zero-shot classification on the test set and return predictions.

    Args:
        test_csv_path: Path to test.csv.
        provider: LLM provider to use.

    Returns:
        List of dicts with id, verdict, scam_type, reason, latency_ms.

    Raises:
        NotImplementedError: Until implemented.
    """
    raise NotImplementedError("TODO: implement run_zero_shot")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="data/processed/test.csv")
    parser.add_argument("--provider", default="ollama")
    args = parser.parse_args()
    results = run_zero_shot(args.data, args.provider)
    print(f"Evaluated {len(results)} samples")
