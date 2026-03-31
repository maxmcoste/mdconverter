import argparse
import os
import uuid
import time
import shutil

from flask import Flask, render_template, request, redirect, url_for, flash, send_file, abort
import mammoth
from markdownify import markdownify
import pymupdf4llm

app = Flask(__name__)
app.secret_key = os.urandom(24)
app.config["MAX_CONTENT_LENGTH"] = 20 * 1024 * 1024  # 20MB

UPLOAD_DIR = os.path.join(os.path.dirname(__file__), "uploads")
ALLOWED_EXTENSIONS = {".docx", ".pdf"}
CLEANUP_AGE_SECONDS = 3600  # 1 hour


def cleanup_old_uploads():
    """Remove upload directories older than CLEANUP_AGE_SECONDS."""
    if not os.path.exists(UPLOAD_DIR):
        return
    now = time.time()
    for name in os.listdir(UPLOAD_DIR):
        path = os.path.join(UPLOAD_DIR, name)
        if os.path.isdir(path) and now - os.path.getmtime(path) > CLEANUP_AGE_SECONDS:
            shutil.rmtree(path, ignore_errors=True)


def convert_docx_to_md(filepath):
    with open(filepath, "rb") as f:
        result = mammoth.convert_to_html(f)
        html = result.value
    return markdownify(html, heading_style="ATX")


def convert_pdf_to_md(filepath):
    return pymupdf4llm.to_markdown(filepath)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():
    cleanup_old_uploads()

    file = request.files.get("file")
    if not file or not file.filename:
        flash("No file selected.", "error")
        return redirect(url_for("index"))

    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        flash("Unsupported file type. Please upload a .docx or .pdf file.", "error")
        return redirect(url_for("index"))

    file_id = uuid.uuid4().hex
    file_dir = os.path.join(UPLOAD_DIR, file_id)
    os.makedirs(file_dir, exist_ok=True)

    original_path = os.path.join(file_dir, f"original{ext}")
    file.save(original_path)

    # Store original filename (without extension) for download naming
    original_name = os.path.splitext(file.filename)[0]
    with open(os.path.join(file_dir, "filename.txt"), "w") as f:
        f.write(original_name)

    try:
        if ext == ".docx":
            md_content = convert_docx_to_md(original_path)
        else:
            md_content = convert_pdf_to_md(original_path)
    except Exception as e:
        shutil.rmtree(file_dir, ignore_errors=True)
        flash(f"Conversion failed: {e}", "error")
        return redirect(url_for("index"))

    md_path = os.path.join(file_dir, "converted.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md_content)

    return redirect(url_for("editor", file_id=file_id))


@app.route("/editor/<file_id>")
def editor(file_id):
    md_path = os.path.join(UPLOAD_DIR, file_id, "converted.md")
    if not os.path.exists(md_path):
        abort(404)

    with open(md_path, "r", encoding="utf-8") as f:
        content = f.read()

    # Read original filename
    name_path = os.path.join(UPLOAD_DIR, file_id, "filename.txt")
    original_name = "converted"
    if os.path.exists(name_path):
        with open(name_path, "r") as f:
            original_name = f.read().strip()

    return render_template("editor.html", content=content, file_id=file_id, filename=original_name)


@app.route("/download/<file_id>", methods=["POST"])
def download(file_id):
    file_dir = os.path.join(UPLOAD_DIR, file_id)
    if not os.path.isdir(file_dir):
        abort(404)

    md_path = os.path.join(file_dir, "converted.md")

    # Save edited content if provided
    edited = request.form.get("content")
    if edited is not None:
        with open(md_path, "w", encoding="utf-8") as f:
            f.write(edited)

    # Read original filename
    name_path = os.path.join(file_dir, "filename.txt")
    download_name = "converted.md"
    if os.path.exists(name_path):
        with open(name_path, "r") as f:
            download_name = f.read().strip() + ".md"

    return send_file(md_path, as_attachment=True, download_name=download_name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8080)
    args = parser.parse_args()

    os.makedirs(UPLOAD_DIR, exist_ok=True)
    app.run(debug=True, port=args.port)
