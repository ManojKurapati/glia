from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
from prometheus_client import make_asgi_app

from src.skills.playbook_redlining import PlaybookRedliner
from src.skills.entity_extraction import EntityExtractor
from src.processing.classifiers import sanitize_text

app = FastAPI(title="GLIA Legal Agent API")

# Add Prometheus metrics
metrics_app = make_asgi_app()
app.mount("/metrics", metrics_app)

# Allow CORS for the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

redliner = PlaybookRedliner()
extractor = EntityExtractor()

class ClauseReviewRequest(BaseModel):
    clause_text: str
    context: str = ""

class EntityExtractionRequest(BaseModel):
    document_text: str

@app.get("/health")
async def health_check():
    return {"status": "ok"}

@app.post("/review_clause")
async def review_clause(request: ClauseReviewRequest):
    try:
        # 1. PII Redaction
        safe_text = sanitize_text(request.clause_text)
        
        # 2. Agent Skill: Playbook Redlining (IRAC)
        result = await redliner.review_clause(safe_text, request.context)
        return {"status": "success", "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/extract_entities")
async def extract_entities(request: EntityExtractionRequest):
    try:
        # 1. PII Redaction
        safe_text = sanitize_text(request.document_text)
        
        # 2. Agent Skill: Entity Extraction
        result = await extractor.extract_from_document(safe_text)
        return {"status": "success", "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("src.main:app", host="0.0.0.0", port=8080, reload=False)
