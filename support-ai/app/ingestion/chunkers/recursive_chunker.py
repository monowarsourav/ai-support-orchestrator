from __future__ import annotations


def recursive_chunk(text: str, chunk_size: int = 900, overlap: int = 150) -> list[tuple[str, int, int]]:
    clean = ' '.join(text.split())
    if not clean:
        return []
    chunks: list[tuple[str, int, int]] = []
    start = 0
    while start < len(clean):
        end = min(len(clean), start + chunk_size)
        chunks.append((clean[start:end], start, end))
        if end == len(clean):
            break
        start = max(0, end - overlap)
    return chunks
