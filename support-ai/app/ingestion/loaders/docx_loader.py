from __future__ import annotations

from io import BytesIO

from docx import Document


def load_docx(content: bytes) -> str:
    document = Document(BytesIO(content))
    return "\n".join(paragraph.text for paragraph in document.paragraphs)
