# 📄 Local OCR Application (Offline, Batch PDF OCR)

A fully local, offline OCR application built with **Python + Streamlit**, capable of extracting text from **large PDFs (200+ pages)**.

Designed for:
- Scanned PDFs
- Digital PDFs
- Batch processing
- Clean copy-paste output
- Modern dark UI

---

## ✨ Features

- Batch PDF OCR
- Automatic scanned vs text PDF detection
- Modern dark UI
- Copy button (GitHub-style)
- Local processing (no internet)
- TXT and DOCX export
- Works on Linux / WSL / macOS

---

## 🛠 Tech Stack

- Python 3
- Streamlit
- Tesseract OCR
- ocrmypdf
- pdf2image

---

## 📦 Installation (Linux / WSL)

### 1. Install system dependencies
```bash
sudo apt update
sudo apt install -y tesseract-ocr tesseract-ocr-eng poppler-utils
