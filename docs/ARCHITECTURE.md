# IntelliBot architecture and data flow
```mermaid
flowchart TD
 A[PDF / TXT upload] --> B[PyMuPDF / TXT loader]
 B --> C[Recursive character text splitter]
 C --> D[SentenceTransformer embeddings]
 D --> E[(ChromaDB persistent vector store)]
 Q[User question] --> R[Top-K cosine similarity retrieval]
 E --> R
 R --> T{Relevant context found?}
 T -- No --> F[Safe not-found response]
 T -- Yes --> P[Prompt: context + recent chat history]
 P --> L[Local Ollama LLM]
 L --> A2[Grounded answer with source names]
```
Streamlit maintains chat history in session state. The vector store persists locally between app restarts. The Ollama LLM is instructed to answer only from retrieved passages; the relevance threshold provides a conservative fallback.
