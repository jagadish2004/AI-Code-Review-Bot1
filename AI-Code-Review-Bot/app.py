import os
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
from dotenv import load_dotenv
from analyzer.reviewer import review_code
from analyzer.security_checker import scan_security
from analyzer.db import init_db, save_review, get_recent_reviews

load_dotenv()
app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 1 * 1024 * 1024
app.config["UPLOAD_FOLDER"] = os.path.join(app.root_path, "uploads")
app.config["SECRET_KEY"] = os.getenv("FLASK_SECRET_KEY", "change-this-secret-key")
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

ALLOWED_EXTENSIONS = {".py", ".js", ".java", ".html", ".css", ".sql", ".php", ".ts", ".jsx", ".tsx", ".cpp", ".c"}

def allowed_file(filename):
    return os.path.splitext(filename.lower())[1] in ALLOWED_EXTENSIONS

@app.route("/")
def index():
    return render_template("index.html", recent=get_recent_reviews())

@app.route("/review", methods=["POST"])
def review():
    code = request.form.get("code", "").strip()
    filename = "pasted_code"
    uploaded = request.files.get("file")

    if uploaded and uploaded.filename:
        filename = secure_filename(uploaded.filename)
        if not allowed_file(filename):
            return jsonify({"error": "Unsupported file type."}), 400
        code = uploaded.read().decode("utf-8", errors="replace")

    if not code:
        return jsonify({"error": "Paste code or upload a source file."}), 400
    if len(code) > 200_000:
        return jsonify({"error": "Code is too large. Limit: 200,000 characters."}), 413

    security = scan_security(code)
    result = review_code(code, filename)
    result["security"] = security
    save_review(filename, result.get("summary", "Review completed"))
    return jsonify(result)

@app.route("/history")
def history():
    return jsonify(get_recent_reviews(limit=20))

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=int(os.getenv("PORT", 5000)), debug=os.getenv("FLASK_DEBUG") == "1")
