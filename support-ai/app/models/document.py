from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Document:
    document_id: str
    filename: str
    text: str
    metadata: dict[str, str] = field(default_factory=dict)
