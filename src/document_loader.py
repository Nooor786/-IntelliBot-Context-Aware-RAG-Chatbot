from pathlib import Path
import fitz

SUPPORTED = {".pdf", ".txt"}

def load_file(path: str | Path) -> tuple[str, str]:
    path = Path(path)
    suffix = path.suffix.lower()
    if suffix not in SUPPORTED:
        raise ValueError(f"Unsupported file type: {suffix}. Upload PDF or TXT.")
    if suffix == ".txt":
        text = path.read_text(encoding="utf-8", errors="replace")
    else:
        pages = []
        try:
            with fitz.open(path) as doc:
                for page_no, page in enumerate(doc, start=1):
                    page_text = page.get_text("text")
                    if page_text.strip():
                        pages.append(f"[Page {page_no}]\n{page_text}")
        except Exception as exc:
            raise ValueError(f"Could not parse PDF {path.name}: {exc}") from exc
        text = "\n\n".join(pages)
    if not text.strip():
        raise ValueError(f"No selectable text found in {path.name}. It may be scanned; OCR is not included.")
    return text, path.name
