import os
import uuid

from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel

from app.agents.orchestrator import process_query
from app.ingestion.ingest import ingest_document

app = FastAPI(title="AI Knowledge Retrieval Platform")

class QueryRequest(BaseModel):
    question: str

@app.get("/")
def home():
    return {"message": "AI Knowledge Retrieval Platform is running!"}

@app.post("/query")
def query_platform(request: QueryRequest):
    answer = process_query(request.question)

    return {
        "question": request.question,
        "answer": answer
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

    with open(file_path, "wb") as f:
        f.write(await file.read())

    chunks = ingest_document(file_path)

    return {
        "message": "Document uploaded successfully!",
        "filename": file.filename,
        "total_chunks": len(chunks)
    }