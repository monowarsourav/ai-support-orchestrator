from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Chunk:
    chunk_id: str
    document_id: str
    source: str
    text: str
    metadata: dict[str, str] = field(default_factory=dict)
    embedding: dict[str, float] = field(default_factory=dict, repr=False)
