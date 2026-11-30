from pathlib import Path
import chromadb
from sentence_transformers import SentenceTransformer
from src.config import CHROMA_PATH, COLLECTION_NAME, EMBEDDING_MODEL

_model = None
_client = None
_collection = None

def embedding_model():
    global _model
    if _model is None:
        _model = SentenceTransformer(EMBEDDING_MODEL)
    return _model

def collection():
    global _client, _collection
    if _collection is None:
        Path(CHROMA_PATH).mkdir(parents=True, exist_ok=True)
        _client = chromadb.PersistentClient(path=CHROMA_PATH)
        _collection = _client.get_or_create_collection(
            name=COLLECTION_NAME,
            metadata={"hnsw:space": "cosine"}
        )
    return _collection

def add_chunks(chunks):
    if not chunks:
        return 0
    model = embedding_model()
    col = collection()
    texts = [x["text"] for x in chunks]
    vectors = model.encode(texts, normalize_embeddings=True).tolist()
    ids = [f'{x["source"]}__{x["chunk_id"]}' for x in chunks]
    metadatas = [{"source": x["source"], "chunk_id": int(x["chunk_id"])} for x in chunks]
    # Upsert makes re-uploading a file replace matching chunk IDs rather than duplicate them.
    col.upsert(ids=ids, documents=texts, embeddings=vectors, metadatas=metadatas)
    return len(chunks)

def search(query: str, top_k: int = 4):
    col = collection()
    if col.count() == 0:
        return []
    qvec = embedding_model().encode([query], normalize_embeddings=True).tolist()
    result = col.query(query_embeddings=qvec, n_results=min(top_k, col.count()), include=["documents", "metadatas", "distances"])
    rows = []
    for doc, meta, distance in zip(result["documents"][0], result["metadatas"][0], result["distances"][0]):
        rows.append({"text": doc, "source": meta.get("source", "unknown"), "chunk_id": meta.get("chunk_id", -1), "distance": float(distance), "similarity": 1.0-float(distance)})
    return rows

def list_sources():
    col = collection()
    if col.count() == 0:
        return []
    data = col.get(include=["metadatas"])
    return sorted({m.get("source", "unknown") for m in data["metadatas"]})

def clear_store():
    global _collection
    client = chromadb.PersistentClient(path=CHROMA_PATH)
    try:
        client.delete_collection(COLLECTION_NAME)
    except Exception:
        pass
    _collection = None
