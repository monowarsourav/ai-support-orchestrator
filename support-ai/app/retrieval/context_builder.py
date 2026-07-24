from __future__ import annotations


def build_context(results) -> str:
    blocks = []
    for hit in results:
        metadata = hit.chunk.metadata or {}
        meta_bits = ', '.join(f'{key}={value}' for key, value in metadata.items())
        blocks.append(f"SOURCE: {hit.chunk.source}\nMETADATA: {meta_bits}\nCONTENT: {hit.chunk.text}")
    return '\n\n---\n\n'.join(blocks)
