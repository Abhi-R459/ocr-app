import subprocess
import tempfile
import os
from pdf2image import convert_from_path
import pytesseract
from docx import Document

def pdf_has_text(pdf_path):
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        subprocess.run(["pdftotext", pdf_path, tmp.name])
        text = open(tmp.name, "r", encoding="utf-8", errors="ignore").read()
        return len(text.strip()) > 50

def ocr_pdf(pdf_path):
    temp_pdf = pdf_path.replace(".pdf", "_ocr.pdf")
    subprocess.run([
        "ocrmypdf",
        "--force-ocr",
        "--optimize", "3",
        pdf_path,
        temp_pdf
    ], check=True)
    return temp_pdf

def extract_text(pdf_path):
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        subprocess.run(["pdftotext", pdf_path, tmp.name])
        return open(tmp.name, "r", encoding="utf-8", errors="ignore").read()

def pdf_to_text(pdf_path):
    if pdf_has_text(pdf_path):
        return extract_text(pdf_path)
    else:
        ocr_pdf_path = ocr_pdf(pdf_path)
        return extract_text(ocr_pdf_path)

def save_docx(text, out_path):
    doc = Document()
    for line in text.split("\n"):
        doc.add_paragraph(line)
    doc.save(out_path)
