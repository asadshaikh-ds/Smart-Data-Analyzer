import os
from flask import Flask, render_template, request, send_file, redirect, abort
from werkzeug.utils import secure_filename

from modules.data_loader import load_data
from modules.data_cleaning import clean_data
from modules.data_validation import validate_data
from modules.data_profiling import profile_data
from modules.quality_score import calculate_quality_score
from modules.eda import generate_eda
from modules.insights import generate_insights
from modules.report_generator import generate_report
from modules.executive_summary import generate_executive_summary


# -------------------------------------------------
# Configuration
# -------------------------------------------------
UPLOAD_FOLDER = "uploads"
REPORT_FOLDER = "static/reports"
ALLOWED_EXTENSIONS = {"csv", "xlsx"}

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["REPORT_FOLDER"] = REPORT_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(REPORT_FOLDER, exist_ok=True)


# -------------------------------------------------
# Helper: Validate File Type
# -------------------------------------------------
def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


# -------------------------------------------------
# Home Route
# -------------------------------------------------
@app.route("/")
def index():
    return render_template("index.html")


# -------------------------------------------------
# Analyze Route
# -------------------------------------------------
@app.route("/analyze", methods=["POST"])
def analyze():

    # 1️⃣ File Validation
    if "file" not in request.files:
        return redirect("/")

    file = request.files["file"]

    if file.filename == "":
        return redirect("/")

    if not allowed_file(file.filename):
        return "Unsupported file format. Please upload CSV or Excel."

    # 2️⃣ Secure File Save
    filename = secure_filename(file.filename)
    file_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
    file.save(file_path)

    # -------------------------------------------------
    # 3️⃣ LOAD RAW DATA
    # -------------------------------------------------
    df_raw = load_data(file_path)

    if df_raw is None:
        return "Error loading file. Please check file format."

    # -------------------------------------------------
    # 4️⃣ RAW VALIDATION (Before Cleaning)
    # -------------------------------------------------
    raw_validation = validate_data(df_raw)

    # -------------------------------------------------
    # 5️⃣ CLEAN DATA (Now returns df + cleaning log)
    # -------------------------------------------------
    df_cleaned, cleaning_log = clean_data(df_raw)

    # -------------------------------------------------
    # 6️⃣ VALIDATION AFTER CLEANING
    # -------------------------------------------------
    cleaned_validation = validate_data(df_cleaned)

    # -------------------------------------------------
    # 7️⃣ PROFILING
    # -------------------------------------------------
    profile = profile_data(df_cleaned)

    # -------------------------------------------------
    # 8️⃣ QUALITY SCORE (Based on CLEANED data)
    # -------------------------------------------------
    quality_score = calculate_quality_score(
        df_cleaned,
        cleaned_validation
    )

    # -------------------------------------------------
    # 9️⃣ EXECUTIVE SUMMARY (Professional)
    # -------------------------------------------------
    executive_summary = generate_executive_summary(
        df_cleaned,
        quality_score,
        raw_validation,
        cleaned_validation,
        cleaning_log
    )

    # -------------------------------------------------
    # 🔟 EDA
    # -------------------------------------------------
    eda_results = generate_eda(df_cleaned)

    # -------------------------------------------------
    # 1️⃣1️⃣ INSIGHTS
    # -------------------------------------------------
    insights = generate_insights(df_cleaned)

    # -------------------------------------------------
    # 1️⃣2️⃣ GENERATE REPORT
    # -------------------------------------------------
    report_path = generate_report(
        df_cleaned,
        cleaned_validation,
        eda_results,
        insights,
        app.config["REPORT_FOLDER"]
    )

    # -------------------------------------------------
    # 1️⃣3️⃣ SAVE CLEANED DATASET
    # -------------------------------------------------
    cleaned_filename = "cleaned_data.csv"
    cleaned_file_path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        cleaned_filename
    )

    df_cleaned.to_csv(cleaned_file_path, index=False)

    # -------------------------------------------------
    # 1️⃣4️⃣ PREVIEW TABLE
    # -------------------------------------------------
    preview_table = df_cleaned.head().to_html(
        classes="table",
        index=False,
        border=0
    )

    # -------------------------------------------------
    # Render Dashboard
    # -------------------------------------------------
    return render_template(
        "result.html",
        profile=profile,
        validation=cleaned_validation,
        raw_validation=raw_validation,
        cleaned_validation=cleaned_validation,
        cleaning_log=cleaning_log,
        insights=insights,
        charts=eda_results["charts"],
        quality_score=quality_score,
        executive_summary=executive_summary,
        report_path=report_path,
        cleaned_file=cleaned_filename,
        preview_table=preview_table
    )


# -------------------------------------------------
# Download Route (Safe)
# -------------------------------------------------
@app.route("/download/<filename>")
def download_file(filename):

    safe_name = secure_filename(filename)
    path = os.path.join(app.config["UPLOAD_FOLDER"], safe_name)

    if not os.path.exists(path):
        abort(404)

    return send_file(path, as_attachment=True)


# -------------------------------------------------
# Run Application
# -------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
