from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class AISettings:
    api_key: str
    base_url: str
    model: str


def load_ai_settings() -> AISettings:
    return AISettings(
        api_key=os.getenv("GROQ_API_KEY", ""),
        base_url=os.getenv("GROQ_BASE_URL", "https://api.groq.com/openai/v1").rstrip("/"),
        model=os.getenv("GROQ_MODEL", "llama-3.1-70b-versatile"),
    )
