import re
from io import BytesIO
from typing import List

from pypdf import PdfReader


def extract_text(file_bytes: bytes, is_pdf: bool = False) -> str:
    """Extract text from a PDF or decode a UTF-8 text file."""
    if not is_pdf:
        return file_bytes.decode("utf-8", errors="replace")
    reader = PdfReader(BytesIO(file_bytes))
    return "\n".join(page.extract_text() or "" for page in reader.pages).strip()


def chunk_text(text: str, chunk_words: int = 180, overlap: int = 35) -> List[str]:
    words = re.findall(r"\S+", text)
    if not words:
        return []
    chunks = []
    step = max(1, chunk_words - overlap)
    for start in range(0, len(words), step):
        chunk = " ".join(words[start:start + chunk_words])
        if chunk:
            chunks.append(chunk)
        if start + chunk_words >= len(words):
            break
    return chunks


def retrieve_context(text: str, question: str, top_k: int = 4) -> List[str]:
    """Rank document chunks with TF-IDF similarity to the question."""
    chunks = chunk_text(text)
    if not chunks:
        return []
    try:
        from sklearn.feature_extraction.text import TfidfVectorizer
        from sklearn.metrics.pairwise import cosine_similarity

        vectorizer = TfidfVectorizer(stop_words="english")
        matrix = vectorizer.fit_transform(chunks + [question])
        scores = cosine_similarity(matrix[-1], matrix[:-1]).flatten()
        ranked = scores.argsort()[::-1][:top_k]
        selected = [chunks[i] for i in ranked if scores[i] > 0]
        return selected or chunks[:min(top_k, len(chunks))]
    except ValueError:
        return chunks[:min(top_k, len(chunks))]


def answer_question(client, model: str, document_text: str, question: str):
    sources = retrieve_context(document_text, question)
    if not sources:
        raise ValueError("No readable document text was found.")
    context = "\n\n---\n\n".join(sources)
    response = client.chat.completions.create(
        model=model,
        temperature=0.2,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a careful document question-answering assistant. "
                    "Answer only using the supplied document excerpts. "
                    "If the answer is not present, say: "
                    "'I couldn't find that information in the document.' "
                    "Do not invent facts. Keep the answer clear and concise."
                ),
            },
            {
                "role": "user",
                "content": f"DOCUMENT EXCERPTS:\n{context}\n\nQUESTION:\n{question}",
            },
        ],
    )
    return {"answer": response.choices[0].message.content.strip(), "sources": sources}
