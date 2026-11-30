import sys
from pathlib import Path
from src.document_loader import load_file
from src.chunker import split_document
folder = Path(sys.argv[1] if len(sys.argv)>1 else "sample_knowledge_base")
for path in sorted(folder.glob("*")):
    if path.suffix.lower() in {".pdf",".txt"}:
        try:
            text, name = load_file(path)
            chunks = split_document(text, name)
            print(f"{name}: {len(text)} characters, {len(chunks)} chunks")
        except Exception as e:
            print(f"{path.name}: ERROR: {e}")
