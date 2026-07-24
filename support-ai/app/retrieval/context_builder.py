from __future__ import annotations


def build_context(results) -> str:
    return "\n\n".join(chunk.text for chunk, _ in results)
