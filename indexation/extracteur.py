import PyPDF2
from docx import Document
from bs4 import BeautifulSoup

# PDF
def extract_pdf(path):

    text = ""

    with open(path, 'rb') as f:

        reader = PyPDF2.PdfReader(f)

        for page in reader.pages:

            t = page.extract_text()

            if t:
                text += t

    return text


# TXT
def extract_txt(path):

    with open(path, 'r', encoding='utf-8') as f:

        return f.read()


# DOCX
def extract_docx(path):

    doc = Document(path)

    return "\n".join([p.text for p in doc.paragraphs])


# HTML
def extract_html(path):

    with open(path, 'r', encoding='utf-8') as f:

        soup = BeautifulSoup(f, 'html.parser')

        return soup.get_text()


# GENERAL
def extract_file(path):

    if path.endswith(".pdf"):
        return extract_pdf(path)

    elif path.endswith(".txt"):
        return extract_txt(path)

    elif path.endswith(".docx"):
        return extract_docx(path)

    elif path.endswith(".html"):
        return extract_html(path)

    else:
        return ""