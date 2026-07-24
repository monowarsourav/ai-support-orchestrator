from __future__ import annotations

from datetime import datetime, timezone


def build_metadata(
    filename: str,
    *,
    page_number: int | None = None,
    chunk_index: int | None = None,
    char_start: int | None = None,
    char_end: int | None = None,
    mime_type: str | None = None,
) -> dict[str, str]:
    metadata: dict[str, str] = {
        'source': filename,
        'ingested_at': datetime.now(timezone.utc).isoformat(),
    }
    if page_number is not None:
        metadata['page_number'] = str(page_number)
    if chunk_index is not None:
        metadata['chunk_index'] = str(chunk_index)
    if char_start is not None:
        metadata['char_start'] = str(char_start)
    if char_end is not None:
        metadata['char_end'] = str(char_end)
    if mime_type:
        metadata['mime_type'] = mime_type
    return metadata
