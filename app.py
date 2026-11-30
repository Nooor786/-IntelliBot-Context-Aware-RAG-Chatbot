from pathlib import Path
import tempfile
import streamlit as st
from src.document_loader import load_file
from src.chunker import split_document
from src.vector_store import add_chunks, list_sources, clear_store
from src.rag import ask, ollama_status, NO_ANSWER

st.set_page_config(page_title="IntelliBot — Document RAG", page_icon="🤖", layout="wide")
st.title("🤖 IntelliBot")
st.caption("Context-aware RAG chatbot · Answers are grounded in documents you upload")
with st.sidebar:
    st.header("Knowledge base")
    uploads = st.file_uploader("Upload PDF or TXT files", type=["pdf", "txt"], accept_multiple_files=True)
    if st.button("Add to knowledge base", type="primary", use_container_width=True):
        if not uploads:
            st.warning("Choose at least one PDF or TXT file.")
        else:
            total = 0
            for uploaded in uploads:
                try:
                    suffix = Path(uploaded.name).suffix.lower()
                    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
                        tmp.write(uploaded.getvalue())
                        tmp_path = tmp.name
                    text, source = load_file(tmp_path)
                    Path(tmp_path).unlink(missing_ok=True)
                    chunks = split_document(text, source)
                    total += add_chunks(chunks)
                    st.success(f"Added {source}: {len(chunks)} chunks")
                except Exception as exc:
                    st.error(f"{uploaded.name}: {exc}")
            st.info(f"Processed {total} chunks.")
    st.divider()
    st.subheader("Indexed documents")
    sources = list_sources()
    if sources:
        for source in sources:
            st.write("📄", source)
    else:
        st.caption("No documents indexed yet.")
    if st.button("Clear knowledge base", use_container_width=True):
        clear_store()
        st.session_state.messages = []
        st.success("Knowledge base cleared.")
        st.rerun()
    st.divider()
    ok, models = ollama_status()
    st.write("Ollama:", "🟢 Connected" if ok else "🔴 Not connected")
    if ok:
        st.caption("Available: " + (", ".join(models) if models else "No model pulled"))
    st.caption("The first embedding run may download the embedding model.")

if "messages" not in st.session_state:
    st.session_state.messages = []
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("sources"):
            with st.expander("Retrieved source passages"):
                for item in msg["sources"]:
                    st.caption(f'{item["source"]} · similarity {item["similarity"]:.3f}')
                    st.write(item["text"])

question = st.chat_input("Ask a question about your uploaded documents...")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)
    with st.chat_message("assistant"):
        with st.spinner("Searching documents and preparing a grounded answer..."):
            history = st.session_state.messages[:-1]
            answer, hits = ask(question, history=history)
        st.markdown(answer)
        if hits:
            with st.expander("Retrieved source passages"):
                for item in hits:
                    st.caption(f'{item["source"]} · similarity {item["similarity"]:.3f}')
                    st.write(item["text"])
    st.session_state.messages.append({"role": "assistant", "content": answer, "sources": hits})
