from __future__ import annotations

from pathlib import Path

from PyPDF2 import PdfReader
from docx import Document


def load_pdf(content: bytes) -> str:
    reader = PdfReader(content)
    return "\n".join(page.extract_text() or "" for page in reader.pages)
