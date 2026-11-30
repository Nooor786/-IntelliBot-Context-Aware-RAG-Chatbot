# IntelliBot — Context-Aware RAG Chatbot
**Code A Nova | Artificial Intelligence Internship Project**

IntelliBot answers questions using only PDF/TXT documents uploaded into its knowledge base. It extracts text, chunks it with `RecursiveCharacterTextSplitter`, creates SentenceTransformer embeddings, stores vectors in ChromaDB, retrieves the top-K relevant chunks, and sends those chunks plus conversation context to a local Ollama LLM. If retrieval is weak or the LLM is unavailable, it uses a safe fallback rather than pretending to know.

> Educational project only. “No hallucinations” cannot be guaranteed by any RAG system. This starter uses source-grounding instructions, relevance thresholds, citations, and fallback behavior to reduce unsupported answers.

## Stack
- Python 3.11+
- LangChain text splitters
- SentenceTransformers embeddings
- ChromaDB persistent vector store
- PyMuPDF PDF parsing
- Streamlit chat UI and session conversation history
- Ollama local LLM (no paid API key required)
- Optional RAGAS evaluation scaffold

## Windows + VS Code setup

### 1. Create and activate virtual environment
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation for this terminal only:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 2. Install and start local Ollama
Install Ollama from https://ollama.com/download/windows, then in a terminal:
```powershell
ollama pull llama3.2:3b
ollama run llama3.2:3b
```
Keep Ollama running. Default endpoint is `http://localhost:11434`.

### 3. Configure environment
```powershell
Copy-Item .env.example .env
```
The default configuration uses local Ollama and requires no API key. Do not commit `.env`.

### 4. Launch IntelliBot
```powershell
streamlit run app.py
```
Upload PDF/TXT documents in the sidebar, click **Add to knowledge base**, then ask questions in the chat.

### 5. Test using sample knowledge documents
Three small sample TXT files are in `sample_knowledge_base/`. Upload them through the app. Example question:
“What is the company's annual leave policy?”
The answer should cite the sample source file. Try asking about a topic not present in the sample documents; the app should return its “not found in the uploaded documents” fallback.

## Other commands
```powershell
python scripts/inspect_documents.py sample_knowledge_base
python scripts/evaluate_retrieval.py
pytest
```
The retrieval evaluation script runs local retrieval checks against the included sample documents. RAGAS is an optional advanced evaluation step; see `docs/EVALUATION.md`.

## Project flow
PDF/TXT upload → PyMuPDF/text extraction → recursive chunking → SentenceTransformer embeddings → ChromaDB persistent collection → top-K similarity retrieval → relevance threshold → grounded prompt + recent conversation turns → Ollama response → source citations.

## Important notes
- The bot is restricted to the uploaded knowledge base; no web search is used.
- The first embedding-model run downloads `sentence-transformers/all-MiniLM-L6-v2` from Hugging Face. After it is cached, embeddings run locally.
- The first Ollama model pull downloads model weights. This is a local model, not a paid API.
- A small similarity threshold is a heuristic, not proof that a question is answerable.
- PDF parsing can fail for scanned/image-only PDFs. OCR is not included; convert/OCR such PDFs before upload.
- ChromaDB and embedding model latency depend on hardware and dataset size. The brief's under-2-second target must be measured on your system; it is not guaranteed.
- Conversation memory is per Streamlit session and is not persisted between browser sessions.
- Never upload confidential company documents to a public repository.

## Deliverables checklist
See `docs/7_DAY_PLAN.md`, `docs/ARCHITECTURE.md`, `docs/EVALUATION.md`, and `PRESENTATION_OUTLINE.md`. For final submission include 3–5 sample knowledge PDFs/TXTs, actual RAGAS metrics, test evidence, screenshots, and a demo video.
