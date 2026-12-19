import os
from flask import Flask, jsonify, render_template, request
from dotenv import load_dotenv
from pypdf import PdfReader
from io import BytesIO
from summarizer import summarize_text

load_dotenv()
app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024  # 10 MB


@app.get("/")
def home():
    return render_template("index.html")


@app.post("/api/summarize")
def summarize():
    text = (request.form.get("text") or "").strip()
    uploaded = request.files.get("file")

    if uploaded and uploaded.filename:
        name = uploaded.filename.lower()
        try:
            if name.endswith(".txt"):
                file_text = uploaded.read().decode("utf-8", errors="replace")
            elif name.endswith(".pdf"):
                reader = PdfReader(BytesIO(uploaded.read()))
                file_text = "\n".join(page.extract_text() or "" for page in reader.pages)
            else:
                return jsonify(error="Please upload a .txt or .pdf file."), 400
            text = (text + "\n" + file_text).strip()
        except Exception:
            return jsonify(error="Could not read the uploaded file. Please check that it is a valid PDF or text file."), 400

    if not text:
        return jsonify(error="Enter some text or upload a document first."), 400
    if len(text) > 100_000:
        return jsonify(error="The input is too large. Please use text under 100,000 characters."), 413

    style = request.form.get("format", "medium").lower()
    if style not in {"short", "medium", "detailed"}:
        style = "medium"

    try:
        result = summarize_text(text, style)
        return jsonify(
            summary=result,
            original_words=len(text.split()),
            summary_words=len(result.split()),
            format=style
        )
    except RuntimeError as exc:
        return jsonify(error=str(exc)), 503
    except Exception:
        app.logger.exception("Summarization failed")
        return jsonify(error="Something went wrong while generating the summary. Please try again."), 500


@app.errorhandler(413)
def too_large(_error):
    return jsonify(error="File is too large. Maximum upload size is 10 MB."), 413


if __name__ == "__main__":
    app.run(debug=os.getenv("FLASK_DEBUG", "false").lower() == "true")
