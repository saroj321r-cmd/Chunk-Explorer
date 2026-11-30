from pypdf import PdfReader


def load_pdf(pdf_path):
    """Read a PDF and return its pages, combined text, and first-page metadata."""
    reader = PdfReader(str(pdf_path))

    pages = []
    for page in reader.pages:
        pages.append(page.extract_text() or "")

    full_text = "\n".join(pages)

    first_page_metadata = {
        "Page number": 1,
        "Page size": str(reader.pages[0].mediabox) if reader.pages else "Not available",
        "PDF metadata": str(reader.metadata) if reader.metadata else "Not available"
    }

    return pages, full_text, first_page_metadata
