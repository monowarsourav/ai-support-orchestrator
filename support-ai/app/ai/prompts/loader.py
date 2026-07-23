from __future__ import annotations

from functools import lru_cache
from pathlib import Path


PROMPTS_ROOT = Path(__file__).resolve().parents[2] / "prompts"
DEFAULT_SYSTEM_PROMPT = PROMPTS_ROOT / "rag_assistant" / "system" / "v1.md"


@lru_cache(maxsize=8)
def load_prompt(path: str | Path = DEFAULT_SYSTEM_PROMPT) -> str:
    prompt_path = Path(path)
    if not prompt_path.is_absolute():
        prompt_path = PROMPTS_ROOT / prompt_path
    return prompt_path.read_text(encoding="utf-8").strip()
