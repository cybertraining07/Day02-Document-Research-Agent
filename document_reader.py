
from pathlib import Path
from pypdf import PdfReader


def read_pdf(file_path):
    """Extract text from a PDF file."""
    reader = PdfReader(file_path)

    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        if text.strip():
            pages.append(
                f"[Page {page_number}]\n{text}"
            )

    return "\n\n".join(pages)


def read_txt(file_path):
    """Read a text file."""
    return Path(file_path).read_text(encoding="utf-8-sig")


def read_document(file_path):
    """Read a supported document based on its extension."""
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    extension = path.suffix.lower()

    if extension == ".pdf":
        content = read_pdf(path)

    elif extension == ".txt":
        content = read_txt(path)

    else:
        raise ValueError(
            "Unsupported file type. Use PDF or TXT."
        )

    if not content.strip():
        raise ValueError(
            "No readable text found in this document. "
            "It may be empty or scanned."
        )

    return content
