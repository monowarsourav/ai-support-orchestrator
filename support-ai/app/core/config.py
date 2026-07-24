from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]
PROMPTS_DIR = BASE_DIR / "app" / "prompts"


@dataclass(frozen=True)
class Settings:
    app_name: str = "AI Support Orchestrator"
    app_version: str = "0.1.0"
    groq_api_key: str = os.getenv("GROQ_API_KEY", "")
    groq_base_url: str = os.getenv("GROQ_BASE_URL", "https://api.groq.com/openai/v1").rstrip("/")
    groq_model: str = os.getenv("GROQ_MODEL", "llama-3.1-70b-versatile")


settings = Settings()
