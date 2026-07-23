from __future__ import annotations

from .config import settings


def is_api_key_configured() -> bool:
    return bool(settings.xai_api_key)
