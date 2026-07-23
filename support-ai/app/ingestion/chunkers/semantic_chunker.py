from __future__ import annotations

from .recursive_chunker import recursive_chunk


def semantic_chunk(text: str) -> list[str]:
    return recursive_chunk(text)
