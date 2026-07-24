from __future__ import annotations

from ..core.config import settings


class LLMClient:
    def __init__(self) -> None:
        self.model = settings.groq_model
        self.base_url = settings.groq_base_url
        self.api_key = settings.groq_api_key
