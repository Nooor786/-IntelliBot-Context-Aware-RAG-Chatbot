# IntelliBot — 5-minute demo outline
1. Problem: company knowledge is distributed across PDF/TXT documents
2. Objective: answer questions only from an uploaded knowledge base
3. Architecture: loader → recursive chunker → embeddings → ChromaDB → top-K retrieval → grounded LLM
4. Demonstrate upload of sample documents
5. Ask an answerable question and show source passages/citations
6. Ask an unsupported question and demonstrate safe fallback
7. Ask a follow-up question to demonstrate conversation context
8. Show retrieval evaluation, RAGAS results when actually measured, and limitations
9. Explain local Ollama setup and privacy advantages
