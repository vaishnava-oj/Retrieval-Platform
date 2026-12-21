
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
