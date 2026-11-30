from src.chunker import split_document
def test_chunker_returns_source_metadata():
    chunks = split_document("alpha " * 500, "example.txt")
    assert chunks and chunks[0]["source"] == "example.txt"
    assert all(c["text"].strip() for c in chunks)
