from flask import Flask, render_template, request, send_file
import os

from services.parser import extract_text_from_pdf
from services.analyzer import analyze_resume

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        resume = request.files["resume"]
        resume_path = os.path.join(UPLOAD_FOLDER, resume.filename)
        resume.save(resume_path)

        resume_text = extract_text_from_pdf(resume_path)
        result = analyze_resume(resume_text)

        # Save feedback report
        with open("resume_feedback.txt", "w", encoding="utf-8") as f:
            for sec, feedback in result["recommendations"].items():
                f.write(f"{sec.upper()} SECTION\n")
                f.write(feedback + "\n\n")

    return render_template("index.html", result=result)

@app.route("/download")
def download_feedback():
    return send_file("resume_feedback.txt", as_attachment=True)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

