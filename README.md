# DocuMind — AI Document Q&A Assistant

A beginner-friendly Python prototype that lets a user upload a text or PDF document and ask questions about its contents. It uses the Google Gemini API to generate answers grounded in the supplied document.

## Features

- Streamlit web interface
- Upload `.txt` and text-based `.pdf` files
- Load a built-in sample document
- Ask questions in natural language
- Prompt instructs the model not to invent information outside the document
- API key read from environment variables or Streamlit secrets
- API key is not included in the repository

## Example

**Input document:** `sample_data/example.txt`

**Question:** `What is machine learning?`

**Example output:**
> Machine Learning is a subset of Artificial Intelligence. It allows computers to learn patterns from data and improve their performance without being explicitly programmed for every individual task.

**Question:** `Who invented the internet?`

**Expected output:**
> I couldn't find that information in the provided document.

*Model wording may vary. The examples demonstrate expected behavior, not guaranteed verbatim output.*

## Requirements

- Python 3.10 or newer
- A Google Gemini API key
- Internet connection

## Run locally (macOS / Windows / Linux)

1. Clone the repository:

   ```bash
   git clone https://github.com/YOUR-USERNAME/ai-document-qa-assistant.git
   cd ai-document-qa-assistant
   ```

2. Create and activate a virtual environment:

   **macOS/Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   **Windows PowerShell**
   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a Gemini API key at [Google AI Studio](https://aistudio.google.com/app/apikey).

5. Create a `.env` file in the project root. Copy the contents of `.env.example` and replace the placeholder with your own key:

   ```env
   GEMINI_API_KEY=PASTE_YOUR_KEY_HERE
   GEMINI_MODEL=gemini-2.5-flash
   ```

   Never commit `.env` or share your API key. The `.gitignore` file excludes it.

6. Start the application:

   ```bash
   streamlit run app.py
   ```

7. Open the local URL printed in the terminal (usually `http://localhost:8501`). Click **Load sample document** or upload your own TXT/PDF, then ask a question.

## Deploy on Streamlit Community Cloud

1. Push this repository to GitHub.
2. Create a new app at [Streamlit Community Cloud](https://share.streamlit.io/).
3. Select your repository, branch, and `app.py`.
4. In the app's **Advanced settings / Secrets**, add:

   ```toml
   GEMINI_API_KEY = "your_real_key"
   GEMINI_MODEL = "gemini-2.5-flash"
   ```

5. Deploy. Do not put the real key in `app.py`, README, screenshots, or GitHub commits.

## GitHub upload steps

Create a new **public** repository named `ai-document-qa-assistant` on GitHub. Do not initialize it with a README if you already have this README locally. In the project folder, run:

```bash
git init
git add .
git commit -m "Build AI document Q&A assistant prototype"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/ai-document-qa-assistant.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. Your submission URL will be:

`https://github.com/YOUR-USERNAME/ai-document-qa-assistant`

## Evaluation checklist

Test the prototype with these cases:

| Test | Input question | Expected behavior |
|---|---|---|
| Answer present | What is machine learning? | Explains ML using the document |
| Answer present | What is supervised learning? | Explains labeled examples |
| Answer absent | Who invented the internet? | Says the information was not found |
| Empty question | Leave question blank | Shows validation message |
| Missing API key | Remove key from environment | Shows setup error |

## Limitations

- This is a prototype, not a medical, legal, or other high-stakes decision system.
- PDF extraction works best with text-based PDFs; scanned PDFs need OCR, which is not included.
- The prototype sends up to 30,000 characters of document text to the Gemini API for each question.
- Model responses can still be incorrect. Verify important answers against the source document.
- API availability, quotas, pricing, and model names can change. Check Google's current Gemini API documentation if the configured model is unavailable.

## Project purpose

This project demonstrates a narrow AI use case: question answering over a user-provided document. The user is someone who needs to retrieve information from a short document quickly. The data source is the uploaded TXT/PDF. The main constraints are document length, text extraction quality, API availability, and answer reliability. Evaluation uses questions whose answers are present and absent from the sample document, plus input-validation tests.
