from __future__ import annotations

from ..models import Chunk


def build_citations(results: list[tuple[Chunk, float]]) -> list[dict[str, object]]:
    return [
        {"chunk_id": chunk.chunk_id, "source": chunk.source, "score": score, "text": chunk.text}
        for chunk, score in results
    ]
