from __future__ import annotations

from ..core.config import settings


class LLMClient:
    def __init__(self) -> None:
        self.model = settings.xai_model
        self.base_url = settings.xai_base_url
        self.api_key = settings.xai_api_key
