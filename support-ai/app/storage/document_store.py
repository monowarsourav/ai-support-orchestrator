from __future__ import annotations

from dataclasses import dataclass, field

from ..models import Document


@dataclass
class DocumentStore:
    documents: dict[str, Document] = field(default_factory=dict)

    def save(self, document: Document) -> None:
        self.documents[document.document_id] = document

    def get(self, document_id: str) -> Document | None:
        return self.documents.get(document_id)
