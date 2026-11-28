from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import Base, engine
from app.api.routes import router
from app.models import legal_document  # noqa: F401

app = FastAPI(title="Nayya AI API", version="0.1.0", description="India-focused legal intelligence platform")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=False, allow_methods=["*"], allow_headers=["*"])
Base.metadata.create_all(bind=engine)
app.include_router(router)

@app.get("/")
def root():
    return {"name": "Nayya AI", "tagline": "Making Justice Understandable, Accessible and Actionable", "docs": "/docs"}
