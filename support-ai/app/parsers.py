from __future__ import annotations

import csv
from io import BytesIO, StringIO
from pathlib import Path

from PyPDF2 import PdfReader
from docx import Document


def extract_text(filename: str, content: bytes) -> str:
    suffix = Path(filename).suffix.lower()
    if suffix in {".txt", ".md", ".log"}:
        return content.decode("utf-8", errors="ignore")
    if suffix == ".csv":
        text_buffer = StringIO(content.decode("utf-8", errors="ignore"))
        rows = list(csv.reader(text_buffer))
        return "\n".join(", ".join(cell for cell in row) for row in rows)
    if suffix == ".pdf":
        reader = PdfReader(BytesIO(content))
        pages = []
        for page in reader.pages:
            pages.append(page.extract_text() or "")
        return "\n".join(pages)
    if suffix == ".docx":
        document = Document(BytesIO(content))
        return "\n".join(paragraph.text for paragraph in document.paragraphs)
    raise ValueError(f"Unsupported file type: {suffix or 'unknown'}")
