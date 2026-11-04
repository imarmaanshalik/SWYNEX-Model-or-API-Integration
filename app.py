import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

st.set_page_config(
    page_title="DocuMind | AI Document Q&A",
    page_icon="📚",
    layout="wide",
)

st.markdown("""
<style>
    .stApp { background: linear-gradient(135deg, #101827 0%, #17243a 55%, #101827 100%); }
    h1, h2, h3, p, label { color: #f4f7fb !important; }
    .hero { padding: 1.5rem 1.7rem; border: 1px solid #33445f; border-radius: 18px;
            background: rgba(28, 43, 65, .8); margin-bottom: 1rem; }
    .muted { color: #b8c6d9 !important; }
    .answer { background: #1c3044; border: 1px solid #3d607e; border-radius: 14px;
              padding: 1rem 1.2rem; color: #f4f7fb; }
    div[data-testid="stFileUploader"] { background: #1b2a40; border-radius: 12px; padding: .5rem; }
    .stButton > button { border-radius: 10px; font-weight: 650; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <h1>📚 DocuMind</h1>
  <p class="muted">Ask questions about your document. Get concise answers grounded in its content.</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.header("⚙️ Settings")
    model_name = st.text_input("Gemini model", value=os.getenv("GEMINI_MODEL", "gemini-2.5-flash"))
    st.caption("The model name can be changed if Google updates model availability.")
    st.divider()
    st.markdown("**Privacy note**")
    st.caption("Your document text is sent to the configured Gemini API when you ask a question. Avoid uploading confidential or sensitive documents.")

api_key = st.secrets.get("GEMINI_API_KEY", os.getenv("GEMINI_API_KEY", "")) if hasattr(st, "secrets") else os.getenv("GEMINI_API_KEY", "")

col1, col2 = st.columns([1, 1], gap="large")
with col1:
    st.subheader("1. Add a document")
    uploaded_file = st.file_uploader("Upload a TXT or PDF file", type=["txt", "pdf"])
    sample_button = st.button("Load sample document", use_container_width=True)

with col2:
    st.subheader("2. Ask a question")
    question = st.text_area("Your question", placeholder="Example: What is machine learning?", height=120)
    ask_button = st.button("✨ Get answer", type="primary", use_container_width=True)

def extract_text(file):
    suffix = Path(file.name).suffix.lower()
    if suffix == ".txt":
        return file.getvalue().decode("utf-8", errors="replace")
    if suffix == ".pdf":
        try:
            from pypdf import PdfReader
            import io
            reader = PdfReader(io.BytesIO(file.getvalue()))
            return "\n".join(page.extract_text() or "" for page in reader.pages)
        except Exception as exc:
            raise RuntimeError(f"Could not read this PDF: {exc}") from exc
    raise ValueError("Please upload a TXT or PDF file.")

if "document_text" not in st.session_state:
    st.session_state.document_text = ""
if "document_name" not in st.session_state:
    st.session_state.document_name = ""

if sample_button:
    sample_path = Path(__file__).parent / "sample_data" / "example.txt"
    st.session_state.document_text = sample_path.read_text(encoding="utf-8")
    st.session_state.document_name = "example.txt"

if uploaded_file is not None:
    try:
        extracted = extract_text(uploaded_file)
        if extracted.strip():
            st.session_state.document_text = extracted
            st.session_state.document_name = uploaded_file.name
        else:
            st.warning("No readable text was found in this file. Try a text-based PDF or TXT file.")
    except Exception as exc:
        st.error(str(exc))

document_text = st.session_state.document_text

if document_text:
    st.success(f"Document ready: {st.session_state.document_name}")
    with st.expander("Preview document text"):
        st.text(document_text[:8000] + ("\n\n[Preview shortened]" if len(document_text) > 8000 else ""))
    if len(document_text) > 30000:
        st.warning("The document is long. Only the first 30,000 characters will be sent to the model.")
else:
    st.info("Upload a TXT/PDF file or load the sample document to get started.")

if ask_button:
    if not document_text.strip():
        st.error("Add a document before asking a question.")
    elif not question.strip():
        st.error("Enter a question first.")
    elif not api_key:
        st.error("Gemini API key not found. Add GEMINI_API_KEY to your .env file or Streamlit secrets.")
    else:
        try:
            client = genai.Client(api_key=api_key)
            prompt = f"""You are a careful document question-answering assistant.
Answer the user's question using ONLY the document below.
If the answer is not stated or reasonably supported by the document, say:
\"I couldn't find that information in the provided document.\"
Do not invent facts. Keep the answer clear and concise.

DOCUMENT:
{document_text[:30000]}

QUESTION:
{question}
"""
            with st.spinner("Reading the document and preparing an answer..."):
                response = client.models.generate_content(
                    model=model_name.strip(),
                    contents=prompt,
                    config=types.GenerateContentConfig(temperature=0.2),
                )
            answer = response.text or "The model returned an empty response. Please try again."
            st.subheader("3. Answer")
            st.markdown(f'<div class="answer">{answer}</div>', unsafe_allow_html=True)
        except Exception as exc:
            st.error(f"Could not get an answer: {exc}")
            st.caption("Check your API key, internet connection, model name, and API quota.")

st.divider()
st.caption("DocuMind prototype • Python + Streamlit + Google Gemini API")
