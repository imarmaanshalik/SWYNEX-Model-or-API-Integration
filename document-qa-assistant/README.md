# Document Q&A Assistant

A small AI prototype that lets a user upload a PDF or TXT document, ask a question, and receive an answer grounded in relevant document passages.

## Defined problem

People often spend time searching long documents for specific facts. This prototype reduces that effort by extracting document text, retrieving relevant passages, and using an AI language model to answer questions. It is intended as a demonstration, not a production document-management system.

## How it works

1. The user uploads a PDF/TXT file (or uses the included sample).
2. The app extracts text.
3. The text is split into overlapping chunks.
4. TF-IDF ranks chunks by similarity to the user's question.
5. The most relevant passages are sent to the configured AI model.
6. The model answers using only those passages and says when the answer is not present.

## Requirements

- Python 3.10 or newer
- An OpenAI API key
- Internet connection for API calls

## Run locally

### macOS / Linux

```bash
git clone https://github.com/YOUR-USERNAME/document-qa-assistant.git
cd document-qa-assistant

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
cp .env.example .env
```

Open `.env` and replace `your_api_key_here` with your own key. Do not share the key or commit `.env`.

Start the app:

```bash
streamlit run app.py
```

Streamlit will show a local URL, usually `http://localhost:8501`.

### Windows

```powershell
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
streamlit run app.py
```

## Example input

Using `data/sample_document.txt`, ask:

> How long will the project take?

## Example output

> The planned implementation takes nine working days across four milestones.

Ask another question:

> Which file types are supported?

Expected answer:

> The prototype supports PDF and TXT files.

Ask something not in the document:

> What is the project budget?

Expected behavior:

> I couldn't find that information in the document.

Exact wording can vary because an AI model generates the response.

## Test

```bash
pytest -q
```

## Project structure

```text
document-qa-assistant/
├── app.py
├── qa_engine.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── data/
│   └── sample_document.txt
└── tests/
    └── test_qa_engine.py
```

## Security

- API keys are read from `.env`, never hard-coded.
- `.env` is excluded by `.gitignore`.
- Use `.env.example` only as a template.
- If a key is accidentally committed, revoke it immediately and create a new one.

## Current limitations

- Scanned/image-only PDFs need OCR; OCR is not included.
- Retrieval uses basic TF-IDF rather than a vector database.
- The app handles one document per session.
- There is no authentication or persistent document storage.
- API usage may incur charges according to the provider's pricing.

## GitHub submission

1. Sign in to GitHub and create a **public** repository named `document-qa-assistant`.
2. Do not initialize it with a README if you already have this project locally.
3. In this folder, run:

```bash
git init
git add .
git status
```

4. Confirm `.env` is NOT listed. Then commit and push:

```bash
git commit -m "Build Document Q&A Assistant AI prototype"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/document-qa-assistant.git
git push -u origin main
```

5. Your submission URL will be:

```text
https://github.com/YOUR-USERNAME/document-qa-assistant
```

Replace `YOUR-USERNAME` with your GitHub username. The URL becomes valid after the repository is created and pushed.
