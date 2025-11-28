# resume_parser.py
import io
import pdfplumber
from docx import Document

def extract_text_from_pdf(file_stream: io.BytesIO) -> str:
    text = []
    with pdfplumber.open(file_stream) as pdf:
        for page in pdf.pages:
            ptext = page.extract_text()
            if ptext:
                text.append(ptext)
    return "\n".join(text)

def extract_text_from_docx(file_stream: io.BytesIO) -> str:
    file_stream.seek(0)
    doc = Document(file_stream)
    paras = [p.text for p in doc.paragraphs if p.text.strip()]
    return "\n".join(paras)

def extract_text_from_text(file_stream: io.BytesIO) -> str:
    file_stream.seek(0)
    try:
        return file_stream.read().decode("utf-8", errors="ignore")
    except:
        return file_stream.read().decode("latin-1", errors="ignore")

def parse_resume(uploaded_file) -> str:
    """
    uploaded_file: Streamlit uploaded file or file-like with .type and .getbuffer()
    """
    content = uploaded_file.getbuffer()
    import io
    bio = io.BytesIO(content)
    fname = uploaded_file.name.lower()
    if fname.endswith(".pdf"):
        return extract_text_from_pdf(bio)
    elif fname.endswith(".docx"):
        return extract_text_from_docx(bio)
    elif fname.endswith(".txt"):
        return extract_text_from_text(bio)
    else:
        # try PDF fallback
        try:
            return extract_text_from_pdf(bio)
        except Exception:
            return extract_text_from_text(bio)
