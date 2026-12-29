
import os
import uuid
from app.agents.conversation_memory import get_history, save_message

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.agents.orchestrator import process_query
from app.ingestion.ingest import ingest_document

app = FastAPI(title="AI Knowledge Retrieval Platform")
class QueryRequest(BaseModel):
    question: str
    conversation_id: str = "default"


app.add_middleware(
    CORSMiddleware,
   allow_origins=[
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "https://frontend-seven-wheat-bni3n888cb.vercel.app"
],
    
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



@app.post("/query")
def query_platform(request: QueryRequest):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    history = get_history(request.conversation_id)

    result = process_query(
        request.question,
        history=history
    )

    answer = result.get("answer")

    if not result.get("requires_clarification", False):
        save_message(
            request.conversation_id,
            request.question,
            answer
        )

    evidence = result.get("evidence", [])

    citations = [
        {
            "source": item.get("source", "unknown"),
            "page_number": item.get("page_number"),
            "chunk_id": item.get("chunk_id"),
            "distance": item.get("distance")
        }
        for item in evidence
    ]

    return {
        "question": request.question,
        "answer": answer,
        "conversation_id": request.conversation_id,
        "query_type": result.get("query_type"),
        "classification_confidence": result.get(
            "classification_confidence"
        ),
        "requires_clarification": result.get(
            "requires_clarification", False
        ),
        "evidence": evidence,
        "citations": citations
    }



@app.get("/")
def home():
    return {
        "message": "AI Knowledge Retrieval Platform is running!"
    }




   


@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    allowed_extensions = [".pdf", ".docx", ".txt", ".csv"]

    extension = os.path.splitext(file.filename)[1].lower()

    if extension not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file format"
        )

    os.makedirs("data/uploads", exist_ok=True)

    filename = str(uuid.uuid4()) + extension
    file_path = os.path.join("data/uploads", filename)

    try:
        with open(file_path, "wb") as f:
            f.write(await file.read())

        chunks = ingest_document(file_path)

        return {
            "message": "Document uploaded successfully!",
            "filename": file.filename,
            "total_chunks": len(chunks)
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
