"""
services.api.app.config — Application settings loaded from environment variables.

Owner: Member 4 (App, Bot & Integration)

All configuration is read from environment variables (populated from .env in
development). Never hard-code secrets here.

Usage:
    from app.config import settings
    print(settings.ml_service_url)
"""

from __future__ import annotations

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Scam Shield API Gateway settings.

    All fields map 1-to-1 with the keys in .env.example.
    """

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_env: str = "development"
    api_port: int = 8000

    # Internal service URLs
    ml_service_url: str = "http://ml_service:8001"
    media_service_url: str = "http://media_service:8002"

    # Database
    database_url: str = "postgresql://scamshield:changeme@postgres:5432/scamshield"

    # Cache
    redis_url: str = "redis://redis:6379/0"

    # External APIs
    google_safe_browsing_api_key: str = "changeme"

    # LLM
    llm_provider: str = "ollama"
    llm_api_key: str = "changeme"
    ollama_base_url: str = "http://host.docker.internal:11434"

    # Bhashini
    bhashini_user_id: str = "changeme"
    bhashini_api_key: str = "changeme"

    # WhatsApp
    whatsapp_token: str = "changeme"
    whatsapp_phone_number_id: str = "changeme"


settings = Settings()
