from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select, func
from app.core.database import get_db
from app.models.legal_document import LegalDocument, LegalChunk
from app.schemas.legal import AskRequest, SearchRequest, DecodeRequest
from app.services.ingestion import save_document
from app.services.retrieval import search_chunks
from app.services.answering import grounded_answer

router = APIRouter(prefix="/api/v1")

@router.get("/health")
def health():
    return {"status": "ok", "product": "Nayya AI", "jurisdiction": "India"}

@router.post("/documents/upload")
async def upload_document(title: str = Form(...), file: UploadFile = File(...), db: Session = Depends(get_db)):
    data = await file.read()
    if len(data) > 20 * 1024 * 1024:
        raise HTTPException(413, "File exceeds 20 MB")
    try:
        doc = save_document(db, title, file.filename or "document.txt", data)
        count = db.scalar(select(func.count()).select_from(LegalChunk).where(LegalChunk.document_id == doc.id))
        return {"id": doc.id, "title": doc.title, "chunks_created": count}
    except ValueError as exc:
        raise HTTPException(400, str(exc))

@router.get("/documents")
def list_documents(db: Session = Depends(get_db)):
    docs = db.scalars(select(LegalDocument).order_by(LegalDocument.id.desc()).limit(100)).all()
    return [{"id": d.id, "title": d.title, "type": d.document_type, "jurisdiction": d.jurisdiction} for d in docs]

@router.post("/search")
def legal_search(payload: SearchRequest, db: Session = Depends(get_db)):
    return [{"score": score, "document_id": doc.id, "title": doc.title,
             "citation": chunk.citation_label, "excerpt": chunk.content[:900], "source_url": doc.source_url}
            for score, chunk, doc in search_chunks(db, payload.query, payload.limit)]

@router.post("/ask")
def ask(payload: AskRequest, db: Session = Depends(get_db)):
    return grounded_answer(db, payload.question)

@router.post("/case/decode")
def decode_case(payload: DecodeRequest):
    return {"status": "needs_review_engine", "message": "Case Decoder endpoint is scaffolded. The next implementation stage will extract facts, issues, arguments, evidence, ratio decidendi, obiter dicta, decision, weaknesses, counterarguments and missing evidence.", "input_characters": len(payload.text), "warning": "Do not treat automated extraction as legal advice."}

@router.post("/case/similarity")
def case_similarity(payload: SearchRequest, db: Session = Depends(get_db)):
    hits = search_chunks(db, payload.query, payload.limit)
    return {"method": "keyword_baseline", "notice": "True precedent similarity requires case metadata, embeddings and legal issue weighting.",
            "matches": [{"document_id": doc.id, "title": doc.title, "excerpt": chunk.content[:600], "baseline_score": score} for score, chunk, doc in hits]}
