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
    xai_api_key: str = os.getenv("XAI_API_KEY", "")
    xai_base_url: str = os.getenv("XAI_BASE_URL", "https://api.x.ai/v1").rstrip("/")
    xai_model: str = os.getenv("XAI_MODEL", "grok-2-latest")


settings = Settings()
