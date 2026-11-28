import fitz
from bs4 import BeautifulSoup
from pathlib import Path
from sqlalchemy.orm import Session
from app.models.legal_document import LegalDocument, LegalChunk

CHUNK_SIZE = 1200
OVERLAP = 180

def extract_text(filename: str, data: bytes) -> str:
    suffix = Path(filename).suffix.lower()
    if suffix == ".pdf":
        with fitz.open(stream=data, filetype="pdf") as pdf:
            return "\n".join(page.get_text("text") for page in pdf)
    if suffix in {".html", ".htm"}:
        return BeautifulSoup(data.decode("utf-8", errors="replace"), "html.parser").get_text("\n")
    if suffix in {".txt", ".md"}:
        return data.decode("utf-8", errors="replace")
    raise ValueError("Supported formats: PDF, HTML, TXT and MD")

def chunk_text(text: str):
    clean = " ".join(text.split())
    chunks, start = [], 0
    while start < len(clean):
        end = min(start + CHUNK_SIZE, len(clean))
        if end < len(clean):
            boundary = clean.rfind(" ", start, end)
            if boundary > start + CHUNK_SIZE // 2:
                end = boundary
        piece = clean[start:end].strip()
        if piece:
            chunks.append(piece)
        if end >= len(clean):
            break
        start = max(end - OVERLAP, start + 1)
    return chunks

def save_document(db: Session, title: str, filename: str, data: bytes, source_url: str | None = None):
    text = extract_text(filename, data)
    if not text.strip():
        raise ValueError("No readable text was found in this document")
    doc = LegalDocument(title=title, source_url=source_url, document_type=Path(filename).suffix.lower().lstrip("."), text=text)
    db.add(doc)
    db.flush()
    for i, content in enumerate(chunk_text(text)):
        db.add(LegalChunk(document_id=doc.id, chunk_index=i, content=content, citation_label=f"{title}, chunk {i+1}"))
    db.commit()
    db.refresh(doc)
    return doc
