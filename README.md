# KnowAI â€“ AI-Based Knowledge Retrieval Platform

## 1. Project Overview

KnowAI is an AI-powered knowledge retrieval platform designed to help users upload documents, ask questions, and retrieve relevant information from their uploaded knowledge sources.

The platform uses Retrieval-Augmented Generation (RAG) and a multi-agent architecture to understand user queries, retrieve relevant document content, and generate evidence-based responses.

## 2. Objectives

- Develop an AI-based document question-answering system.
- Support document ingestion and text extraction.
- Retrieve relevant information using semantic search.
- Generate answers supported by retrieved evidence.
- Use multiple AI agents for query processing and response validation.
- Provide a simple web interface for interacting with the system.

## 3. Technologies Used

| Component | Technology |
|---|---|
| Frontend | React.js, CSS, Vite |
| Backend | Python, FastAPI |
| Language | Python, JavaScript |
| Embeddings | Sentence Transformers |
| Vector Database | FAISS |
| Text Processing | TF-IDF / document chunking |
| AI Model Integration | Google Gemini API |
| API Communication | REST API |
| Version Control | Git and GitHub |

## 4. System Architecture

The platform follows a Retrieval-Augmented Generation (RAG) architecture with multiple specialized agents.

### Main Workflow

1. **Document Upload:** Users upload knowledge documents.
2. **Document Processing:** The system extracts text and divides it into smaller chunks.
3. **Embedding Generation:** Text chunks are converted into vector embeddings.
4. **Vector Storage:** Embeddings are stored using FAISS.
5. **Query Understanding:** The Query Analyzer identifies the user's query type.
6. **Information Retrieval:** The Retrieval Agent searches for relevant document content.
7. **Response Generation:** The Response Generator prepares an answer using retrieved evidence.
8. **Response Validation:** The Validation Agent checks whether sufficient supporting evidence is available.
9. **Answer Display:** The frontend displays the response and supporting sources.

### Multi-Agent Components

- Query Analyzer Agent
- Retrieval Agent
- Response Generator Agent
- Validation Agent
- Clarification Agent
- Conversation Memory

## 5. Key Features

- Document upload and processing.
- Knowledge retrieval from uploaded documents.
- AI-based question answering.
- Evidence and source display.
- Query classification.
- Clarification for ambiguous questions.
- Conversation context support.
- Voice input through the microphone.
- Text-to-speech using the Read Answer feature.
- React-based user interface.

## 6. Project Structure

```text
AI_Knowledge_Retrieval_Platform/
â”‚
â”œâ”€â”€ app/
â”‚   â”œâ”€â”€ agents/
â”‚   â”‚   â”œâ”€â”€ orchestrator.py
â”‚   â”‚   â”œâ”€â”€ query_analyzer.py
â”‚   â”‚   â”œâ”€â”€ retrieval_agent.py
â”‚   â”‚   â”œâ”€â”€ response_generator.py
â”‚   â”‚   â”œâ”€â”€ validation_agent.py
â”‚   â”‚   â”œâ”€â”€ clarification_agent.py
â”‚   â”‚   â””â”€â”€ conversation_memory.py
â”‚   â”‚
â”‚   â”œâ”€â”€ api/
â”‚   â”‚   â””â”€â”€ main.py
â”‚   â”‚
â”‚   â”œâ”€â”€ ingestion/
â”‚   â”œâ”€â”€ retrieval/
â”‚   â””â”€â”€ embeddings/
â”‚
â”œâ”€â”€ frontend/
â”‚   â”œâ”€â”€ src/
â”‚   â”‚   â”œâ”€â”€ App.jsx
â”‚   â”‚   â”œâ”€â”€ App.css
â”‚   â”‚   â””â”€â”€ main.jsx
â”‚   â”œâ”€â”€ package.json
â”‚   â””â”€â”€ vite.config.js
â”‚
â”œâ”€â”€ data/
â”‚   â””â”€â”€ sample_docs/
â”‚
â”œâ”€â”€ requirements.txt
â”œâ”€â”€ .gitignore
â””â”€â”€ README.md
```

## 7. Installation and Execution

### Prerequisites

- Python 3.11 or a compatible Python version
- Node.js and npm
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/vaishnava-oj/Retrieval-Platform.git
cd Retrieval-Platform
```

### Step 2: Set Up the Python Environment

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

### Step 3: Configure Environment Variables

Create a `.env` file in the project root and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Keep your API key private. Do not upload the `.env` file to GitHub.

### Step 4: Start the Backend

From the project root:

```powershell
python -m uvicorn app.api.main:app --host 127.0.0.1 --port 8000
```

Backend address:

`http://127.0.0.1:8000`

### Step 5: Start the Frontend

Open a second terminal:

```powershell
cd frontend
npm install
npm run dev
```

Open the frontend address shown in the terminal, usually:

`http://localhost:5173`

## 8. Testing

The following functionalities have been tested during development:

- Backend server startup.
- Frontend and backend connectivity.
- Document upload.
- Document retrieval.
- Factual question answering.
- Supporting evidence display.
- Clarification for ambiguous queries.
- Microphone-based voice input.
- Text-to-speech response playback.

**Known limitation:** Follow-up questions can retrieve the previous topic, but generating a more detailed elaboration for every follow-up query still needs improvement.

## 9. Future Enhancements

- Improve contextual follow-up question answering

## Evidence and Demo

View the [project evidence folder](./project_evidence/) for screenshots of KnowAI and a demo video of the Read Answer feature.


