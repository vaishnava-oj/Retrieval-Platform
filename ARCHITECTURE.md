
# KnowAI System Architecture

## Architecture Diagram

```mermaid
flowchart TD
    U["User"] --> FE["React Frontend - KnowAI"]

    FE --> VOICE["Web Speech API<br/>Voice Input and Text-to-Speech"]
    FE <-->|"REST API / JSON"| API["FastAPI Backend"]

    API --> ORCH["Multi-Agent Orchestrator"]

    subgraph INGEST["Document Ingestion Pipeline"]
        DOC["PDF / DOCX / TXT / CSV"] --> LOAD["Document Loader"]
        LOAD --> CHUNK["Text Chunking"]
        CHUNK --> EMB["Sentence Transformer Embeddings"]
        EMB --> FAISS[("FAISS Vector Store")]
    end

    subgraph AGENTS["Multi-Agent Query Processing"]
        ORCH --> QA["Query Analyzer Agent"]
        QA --> CLARIFY["Clarification Agent"]
        QA --> RET["Retrieval Agent"]
        RET --> FAISS
        RET --> GEN["Response Generator Agent"]
        GEN --> GEM["Gemini API"]
        GEN --> VALID["Validation Agent"]
        VALID --> RESP["Evidence-Based Response"]
        MEM["Conversation Memory"] <--> ORCH
    end

    CLARIFY --> API
    RESP --> API
    API --> FE
    FE --> U
```

## 1. Architecture Overview

KnowAI follows a Retrieval-Augmented Generation (RAG) architecture integrated with a multi-agent processing system.

The system retrieves relevant information from uploaded documents and uses it to generate evidence-based responses to user queries.

## 2. Frontend Layer

The frontend is developed using React.

It provides the user interface for:

- Uploading documents.
- Submitting questions.
- Viewing generated answers.
- Displaying supporting evidence.
- Voice input using Web Speech API.
- Text-to-speech using browser speech capabilities.

## 3. Backend Layer

The backend is developed using FastAPI.

It handles frontend requests and coordinates the complete query-processing workflow through the Multi-Agent Orchestrator.

## 4. Document Ingestion Pipeline

Uploaded documents are processed through the following stages:

1. Document Loader extracts text from PDF, DOCX, TXT and CSV files.
2. Text Chunking divides the extracted content into smaller sections.
3. Sentence Transformers generate vector embeddings.
4. FAISS stores the embeddings for efficient similarity-based retrieval.

## 5. Multi-Agent Processing

The system uses multiple specialized agents.

### Query Analyzer Agent
Identifies the type and nature of the user's query.

### Clarification Agent
Handles ambiguous or incomplete questions by requesting additional information.

### Retrieval Agent
Searches the FAISS vector store and retrieves relevant document content.

### Response Generator Agent
Generates responses using retrieved information and the configured Gemini API integration.

### Validation Agent
Checks the generated response against the available supporting evidence.

### Conversation Memory
Maintains conversation context to support follow-up questions.

## 6. Response Delivery

The validated response and supporting evidence are returned through the FastAPI backend and displayed in the React frontend.

## 7. Data Flow

The system has two main workflows.

### Document Processing Workflow

Document Upload → Text Extraction → Chunking → Embedding Generation → FAISS Vector Storage

### Question Answering Workflow

User Query → Query Analysis → Document Retrieval → Response Generation → Validation → Evidence-Based Answer

## 8. Technologies Used

- React
- FastAPI
- Python
- Sentence Transformers
- FAISS
- Gemini API
- Web Speech API

## 9. Design Objective

The architecture is designed to provide document-grounded question answering, supporting evidence, clarification of ambiguous queries and conversational context management.
