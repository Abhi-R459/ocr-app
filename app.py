import streamlit as st
import tempfile
import html
import streamlit.components.v1 as components
from ocr_engine import pdf_to_text, save_docx

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="Local OCR App",
    page_icon="📄",
    layout="wide"
)

# --------------------------------------------------
# DARK MODE BASE STYLES
# --------------------------------------------------
st.markdown("""
<style>
html, body, [class*="css"] {
    background-color: #0e1117;
    color: #fafafa;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# HEADER
# --------------------------------------------------
st.title("📄 Local OCR Application")
st.caption("Batch PDF OCR • Offline • Large PDFs Supported")

# --------------------------------------------------
# LAYOUT
# --------------------------------------------------
left, right = st.columns([1, 2], gap="large")

# --------------------------------------------------
# LEFT PANEL
# --------------------------------------------------
with left:
    st.subheader("Upload PDFs")
    uploaded_files = st.file_uploader(
        "Select one or more PDF files",
        type=["pdf"],
        accept_multiple_files=True
    )
    process_btn = st.button("Start OCR", use_container_width=True)

# --------------------------------------------------
# RIGHT PANEL PLACEHOLDER
# --------------------------------------------------
with right:
    st.subheader("Extracted Text")
    viewer_placeholder = st.empty()

# --------------------------------------------------
# PROCESSING
# --------------------------------------------------
if process_btn and uploaded_files:
    collected_text = []

    with st.spinner("Processing PDFs… This may take time for large files."):
        for file in uploaded_files:
            with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                tmp.write(file.read())
                pdf_path = tmp.name

            text = pdf_to_text(pdf_path)
            collected_text.append(
                f"\n\n===== {file.name} =====\n\n{text}"
            )

    final_text = "\n".join(collected_text)
    safe_text = html.escape(final_text)

    # --------------------------------------------------
    # ISOLATED HTML VIEWER (THE FIX)
    # --------------------------------------------------
    viewer_html = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
body {{
    margin: 0;
    background-color: #0e1117;
    color: #e6edf3;
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
}}

#container {{
    position: relative;
}}

#header {{
    position: sticky;
    top: 0;
    background-color: #161b22;
    padding: 8px 12px;
    border-top-left-radius: 8px;
    border-top-right-radius: 8px;
    display: flex;
    justify-content: flex-end;
    z-index: 5;
}}

#copyBtn {{
    background: transparent;
    color: #8b949e;
    border: 1px solid #30363d;
    border-radius: 6px;
    padding: 4px 8px;
    font-size: 12px;
    cursor: pointer;
    display: flex;
    align-items: center;
    gap: 6px;
}}

#copyBtn:hover {{
    background-color: #21262d;
    color: #e6edf3;
}}

#toast {{
    position: absolute;
    top: 42px;
    right: 12px;
    background-color: #21262d;
    color: #e6edf3;
    padding: 4px 8px;
    border-radius: 6px;
    font-size: 12px;
    opacity: 0;
    transition: opacity 0.3s ease;
    pointer-events: none;
    border: 1px solid #30363d;
}}

#textBox {{
    background-color: #161b22;
    padding: 16px;
    border-bottom-left-radius: 8px;
    border-bottom-right-radius: 8px;
    max-height: 500px;
    overflow-y: auto;
    white-space: pre-wrap;
    word-break: break-word;
    line-height: 1.45;
    font-size: 13px;
}}

/* ---- DARK SCROLLBAR ---- */
#textBox::-webkit-scrollbar {{
    width: 8px;
}}

#textBox::-webkit-scrollbar-track {{
    background: #161b22;
}}

#textBox::-webkit-scrollbar-thumb {{
    background-color: #30363d;
    border-radius: 8px;
}}

#textBox::-webkit-scrollbar-thumb:hover {{
    background-color: #484f58;
}}
</style>
</head>

<body>
<div id="container">

    <div id="header">
        <button id="copyBtn" onclick="
            navigator.clipboard.writeText(
                document.getElementById('textBox').innerText
            );
            const t = document.getElementById('toast');
            t.style.opacity = '1';
            setTimeout(() => t.style.opacity = '0', 1500);
        ">
            📋 Copy
        </button>
    </div>

    <div id="toast">Copied</div>

    <pre id="textBox">{safe_text}</pre>

</div>
</body>
</html>
"""

    viewer_placeholder.components = components.html(
        viewer_html,
        height=560,
        scrolling=False
    )

    # --------------------------------------------------
    # DOWNLOADS
    # --------------------------------------------------
    col1, col2 = st.columns(2)

    with col1:
        st.download_button(
            "Download TXT",
            final_text,
            file_name="ocr_output.txt"
        )

    with col2:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".docx") as docx_tmp:
            save_docx(final_text, docx_tmp.name)
            st.download_button(
                "Download DOCX",
                open(docx_tmp.name, "rb"),
                file_name="ocr_output.docx"
            )

elif process_btn:
    st.warning("Please upload at least one PDF.")
