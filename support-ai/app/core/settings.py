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
        api_key=os.getenv("XAI_API_KEY", ""),
        base_url=os.getenv("XAI_BASE_URL", "https://api.x.ai/v1").rstrip("/"),
        model=os.getenv("XAI_MODEL", "grok-2-latest"),
    )
