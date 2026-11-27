import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI
from pypdf import PdfReader

from qa_engine import answer_question, extract_text, retrieve_context

load_dotenv()

st.set_page_config(page_title="Document Q&A Assistant", page_icon="📄", layout="wide")
st.title("📄 Document Q&A Assistant")
st.caption("Upload a PDF or text file, ask a question, and get an AI answer grounded in the document.")

api_key = os.getenv(    "OPENAI_API_KEY",    st.secrets.get("OPENAI_API_KEY", "")).strip()
model = os.getenv("OPENAI_MODEL", "gpt-4o-mini").strip()

with st.sidebar:
    st.header("Configuration")
    st.write("AI model:", model)
    if api_key:
        st.success("API key detected")
    else:
        st.warning("API key not found. Add OPENAI_API_KEY to your .env file.")
    st.markdown("---")
    st.markdown("**Privacy note:** Files are processed in this app session and document text is sent to the configured AI provider when you ask a question.")

uploaded = st.file_uploader("Upload a document", type=["pdf", "txt"])
sample_path = Path("data/sample_document.txt")

if uploaded:
    raw = uploaded.getvalue()
    if uploaded.name.lower().endswith(".pdf"):
        text = extract_text(raw, is_pdf=True)
    else:
        text = raw.decode("utf-8", errors="replace")
    document_name = uploaded.name
else:
    st.info("No file uploaded. The included sample document is loaded so you can try the prototype immediately.")
    text = sample_path.read_text(encoding="utf-8") if sample_path.exists() else ""
    document_name = "sample_document.txt"

if text.strip():
    st.success(f"Loaded **{document_name}** — {len(text.split())} words")
    with st.expander("Preview document text"):
        st.text(text[:6000] + ("\n\n[Preview truncated]" if len(text) > 6000 else ""))

    question = st.text_input("Your question", placeholder="Example: What are the three main project milestones?")
    if st.button("Ask AI", type="primary", disabled=not question.strip()):
        if not api_key:
            st.error("Add your API key to .env before asking an AI-generated question. See README.md.")
        else:
            try:
                client = OpenAI(api_key=api_key)
                with st.spinner("Reading the document and generating an answer..."):
                    result = answer_question(client, model, text, question)
                st.subheader("Answer")
                st.write(result["answer"])
                st.caption("The answer is based on the retrieved document passages.")
                with st.expander("Sources used"):
                    for i, chunk in enumerate(result["sources"], 1):
                        st.markdown(f"**Passage {i}**")
                        st.write(chunk)
            except Exception as exc:
                st.error(f"Could not generate an answer: {exc}")
else:
    st.error("The selected document contains no readable text.")
