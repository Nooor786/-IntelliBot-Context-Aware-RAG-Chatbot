from src.document_loader import load_file
from src.chunker import split_document
from src.vector_store import add_chunks, search
from pathlib import Path

def main():
    for p in Path("sample_knowledge_base").glob("*.txt"):
        text, name = load_file(p)
        add_chunks(split_document(text, name))
    cases = [
        ("How many annual leave days do full-time employees receive?", "company_policy.txt"),
        ("How do I request reimbursement for travel?", "travel_expenses.txt"),
        ("What are the password requirements?", "it_security.txt"),
    ]
    passed = 0
    for question, expected in cases:
        hits = search(question, top_k=4)
        sources = [h["source"] for h in hits]
        ok = expected in sources
        passed += int(ok)
        print(("PASS" if ok else "CHECK"), "|", question, "| retrieved:", sources)
    print(f"Retrieval source-hit rate: {passed}/{len(cases)}. This is a tiny smoke test, not a RAGAS score.")
if __name__ == "__main__":
    main()
