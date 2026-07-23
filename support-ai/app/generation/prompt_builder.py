from __future__ import annotations

from pathlib import Path

from ..core.config import PROMPTS_DIR


def load_prompt(name: str) -> str:
    return (PROMPTS_DIR / name).read_text(encoding="utf-8").strip()
