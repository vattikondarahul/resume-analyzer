import pdfplumber


def extract_resume_text(uploaded_file):
    """Extract selectable text from each page of an uploaded PDF."""
    try:
        uploaded_file.seek(0)
        page_texts = []
        with pdfplumber.open(uploaded_file) as pdf:
            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    page_texts.append(text)
        return "\n".join(page_texts)
    except Exception as exc:
        raise ValueError(f"Could not read this PDF: {exc}") from exc
