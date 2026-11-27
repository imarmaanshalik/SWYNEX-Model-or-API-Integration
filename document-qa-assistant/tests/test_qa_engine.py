from qa_engine import chunk_text, retrieve_context


def test_chunk_text_returns_content():
    chunks = chunk_text("one two three four five", chunk_words=3, overlap=1)
    assert chunks
    assert "one" in chunks[0]


def test_retrieve_context_returns_relevant_passage():
    text = (
        "The project takes nine working days across four milestones. "
        "The prototype supports PDF and TXT files. "
        "Scanned PDFs may require OCR."
    )
    results = retrieve_context(text, "How long will the project take?", top_k=2)
    assert results
    assert any("nine working days" in item for item in results)
