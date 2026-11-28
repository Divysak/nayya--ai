from sqlalchemy import select, or_
from sqlalchemy.orm import Session
from app.models.legal_document import LegalChunk, LegalDocument

STOP = {"the", "a", "an", "is", "are", "of", "in", "to", "and", "for", "what", "how", "under", "law", "india"}

def terms(query: str):
    return [w.lower().strip(".,?!:;()[]{}\"'") for w in query.split() if len(w) > 2 and w.lower() not in STOP]

def search_chunks(db: Session, query: str, limit: int = 10):
    words = terms(query)
    if not words:
        return []
    conditions = [LegalChunk.content.ilike(f"%{word}%") for word in words]
    rows = db.execute(select(LegalChunk, LegalDocument).join(LegalDocument, LegalChunk.document_id == LegalDocument.id).where(or_(*conditions)).limit(250)).all()
    scored = []
    for chunk, doc in rows:
        content = chunk.content.lower()
        score = sum(content.count(word) for word in words)
        scored.append((score, chunk, doc))
    scored.sort(key=lambda x: x[0], reverse=True)
    return scored[:limit]
