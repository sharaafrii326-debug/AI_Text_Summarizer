# ClearBrief – AI Text Summarizer

A Python Flask web application that uses an LLM API to turn long text, articles, and PDF/TXT documents into **Short**, **Medium**, or **Detailed** summaries.

## Features

- Paste text or upload a `.txt` / `.pdf` document.
- Generate short, medium, and detailed summaries.
- Display original and summary word counts.
- Copy the generated summary.
- Clear the input and output.
- Loading state and user-friendly error messages.
- Splits long text into sections before summarizing.
- Keeps API credentials in an environment file (not in source code).

## Technology stack

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python, Flask
- **AI integration:** OpenAI Chat Completions API (`gpt-4o-mini` by default)
- **Libraries:** Requests, python-dotenv, pypdf

## Project structure

```text
ai-text-summarizer/
├── app.py
├── summarizer.py
├── llm_handler.py
├── templates/
│   └── index.html
├── static/
│   ├── style.css
│   └── script.js
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Run locally (Windows PowerShell)

1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

4. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

5. Create your local environment file:

   ```powershell
   Copy-Item .env.example .env
   ```

6. Open `.env` and replace `your_openai_api_key_here` with your own API key. Do not share this key or upload `.env` to GitHub.
7. Start the app:

   ```powershell
   python app.py
   ```

8. Open **http://127.0.0.1:5000** in your browser.

## API endpoint

`POST /api/summarize`

Send multipart form data:
- `text` – source text (optional if a file is uploaded)
- `format` – `short`, `medium`, or `detailed`
- `file` – optional `.txt` or `.pdf` file

Successful response:

```json
{
  "summary": "Generated summary...",
  "original_words": 120,
  "summary_words": 35,
  "format": "short"
}
```

## Before pushing to GitHub

- Keep `.env` private. The `.gitignore` file excludes it.
- Never paste an API key into Python, JavaScript, HTML, or README files.
- If you accidentally commit a key, revoke it with the provider and create a new one.
- Add screenshots of your running application to the repository if you want to show its interface.

## Notes

- The app requires a valid OpenAI API key and internet access to generate AI summaries.
- PDF summarization depends on extractable text. Scanned/image-only PDFs need OCR, which is not included.
- Large inputs are split into sections; the section summaries are combined into a final summary.
- AI-generated summaries can omit details. Check important information against the original document.
