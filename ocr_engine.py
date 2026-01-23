import subprocess
import tempfile
import re
from pdf2image import convert_from_path
import pytesseract
from docx import Document

# --------------------------------------------------
# INTERNAL UTILS
# --------------------------------------------------
def _clean_xml_text(text: str) -> str:
    # Remove XML-invalid control characters
    return re.sub(r"[\x00-\x08\x0B\x0C\x0E-\x1F]", "", text)

# --------------------------------------------------
# PDF TEXT CHECK
# --------------------------------------------------
def pdf_has_text(pdf_path):
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        subprocess.run(
            ["pdftotext", pdf_path, tmp.name],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        text = open(tmp.name, "r", encoding="utf-8", errors="ignore").read()
        return len(text.strip()) > 50

# --------------------------------------------------
# OCR PIPELINE
# --------------------------------------------------
def ocr_pdf(pdf_path):
    temp_pdf = pdf_path.replace(".pdf", "_ocr.pdf")
    subprocess.run(
        [
            "ocrmypdf",
            "--force-ocr",
            "--optimize", "3",
            pdf_path,
            temp_pdf
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    return temp_pdf

def extract_text(pdf_path):
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        subprocess.run(
            ["pdftotext", pdf_path, tmp.name],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        return open(tmp.name, "r", encoding="utf-8", errors="ignore").read()

def pdf_to_text(pdf_path):
    if pdf_has_text(pdf_path):
        return extract_text(pdf_path)
    else:
        return extract_text(ocr_pdf(pdf_path))

# --------------------------------------------------
# SAFE DOCX EXPORT
# --------------------------------------------------
def save_docx(text, out_path):
    doc = Document()

    for line in text.splitlines():
        safe_line = _clean_xml_text(line)
        if safe_line.strip():
            doc.add_paragraph(safe_line)

    doc.save(out_path)
