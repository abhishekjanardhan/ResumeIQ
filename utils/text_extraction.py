import PyPDF2
from docx import Document

def extract_text_from_pdf(file):
    text = ""

    try:
        pdf_reader = PyPDF2.PdfReader(file)

        for page in pdf_reader.pages:
            text += page.extract_text()

        return text

    except Exception as e:
        return f"Error reading PDF: {e}"


def extract_text_from_docx(file):
    try:
        doc = Document(file)

        text = "\n".join(
            [paragraph.text for paragraph in doc.paragraphs]
        )

        return text

    except Exception as e:
        return f"Error reading DOCX: {e}"