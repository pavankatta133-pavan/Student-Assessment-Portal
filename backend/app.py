from flask import Flask, render_template, request, session
import pandas as pd
import os
import csv
from datetime import datetime
from proctoring.violation_logger import set_log_file
from backend.database import (
    create_tables,
    save_result,
    get_all_results,
    get_total_exams,
    get_total_students,
    get_average_score,
    get_high_risk_students,
    search_student
)
from flask import send_file
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

# =====================================================
# PROJECT PATH
# =====================================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates"),
    static_folder=os.path.join(BASE_DIR, "static")
)
# Create database if it doesn't exist
create_tables()

app.secret_key = "student_assessment_secret"



# =====================================================
# LOAD DATASET
# =====================================================

df = pd.read_csv(os.path.join(BASE_DIR, "data", "cleaned_questions.csv"))

print("Dataset Loaded Successfully")
print(df.head())


# =====================================================
# HOME PAGE
# =====================================================

@app.route("/")
def home():
    return render_template("index.html")


# =====================================================
# LOGIN PAGE
# =====================================================

@app.route("/login")
def login():
    return render_template("login.html")


# =====================================================
# START EXAM
# =====================================================

@app.route("/exam", methods=["POST"])
def exam():

    student_name = request.form["name"]
    domain = request.form["domain"]
    difficulty = request.form["difficulty"]
    num_questions = int(request.form["num_questions"])

    # -----------------------------
    # Create Log File
    # -----------------------------

    logs_dir = os.path.join(BASE_DIR, "logs")
    os.makedirs(logs_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    log_filename = f"violations_{student_name}_{timestamp}.csv"

    log_path = os.path.join(logs_dir, log_filename)

    set_log_file(log_path)

    current_log = os.path.join(logs_dir, "current_log.txt")

    with open(current_log, "w") as file:
        file.write(log_path)

    session["log_file"] = log_path

    # -----------------------------
    # FILTER QUESTIONS
    # -----------------------------

    filtered = df[
        (df["Domain"].astype(str).str.lower() == domain.lower()) &
        (df["Difficulty"].astype(str).str.lower() == difficulty.lower())
    ]

    # -----------------------------
    # DEBUG
    # -----------------------------

    print("=" * 60)
    print("Student Name :", student_name)
    print("Domain       :", domain)
    print("Difficulty   :", difficulty)
    print("Questions    :", len(filtered))
    print("=" * 60)

    if len(filtered) == 0:
        return "<h2>No questions found for selected Domain/Difficulty.</h2>"

    questions = filtered.sample(
        n=min(num_questions, len(filtered)),
        random_state=42
    )
    session["questions"] = questions.to_dict(orient="records")
    session["student_name"] = student_name
    session["domain"] = domain
    session["difficulty"] = difficulty

    return render_template(
        "exam.html",
        student_name=student_name,
        domain=domain,
        difficulty=difficulty,
        questions=questions.to_dict(orient="records")
    )


# =====================================================
# SUBMIT EXAM
# =====================================================

@app.route("/submit", methods=["POST"])
def submit():

    print("SUBMIT FUNCTION EXECUTED")

    questions = session.get("questions", [])

    questions = session.get("questions", [])
    student_name = session.get("student_name", "Student")
    domain = session.get("domain", "")
    difficulty = session.get("difficulty", "")

    score = 0

    for question in questions:

        question_id = str(question["question_id"])

        student_answer = request.form.get(question_id)

        correct_answer = str(question["correct_answer"]).lower()

        if student_answer and student_answer.lower() == correct_answer:
            score += 1

    total = len(questions)

    percentage = round((score / total) * 100, 2) if total > 0 else 0

    # -----------------------------
    # Read Violations
    # -----------------------------

    violations = []

    log_file = session.get("log_file")

    if log_file and os.path.exists(log_file):

        with open(log_file, "r") as file:

            reader = csv.DictReader(file)

            for row in reader:
                violations.append(row)

    # -----------------------------
    # Count Violations
    # -----------------------------

    mobile_count = 0
    left_count = 0
    right_count = 0
    no_face_count = 0
    multiple_count = 0

    for row in violations:

        violation = row["Violation"]

        if "Mobile" in violation:
            mobile_count += 1

        elif "Looking Left" in violation:
            left_count += 1

        elif "Looking Right" in violation:
            right_count += 1

        elif "No Face" in violation:
            no_face_count += 1

        elif "Multiple" in violation:
            multiple_count += 1

    total_violations = len(violations)

    # -----------------------------
    # Risk
    # -----------------------------

    if total_violations <= 2:
        risk = "LOW"

    elif total_violations <= 6:
        risk = "MEDIUM"

    else:
        risk = "HIGH"

    ai_summary = (
    f"The student committed {total_violations} violations during the examination. "
    f"Mobile Phone: {mobile_count}, "
    f"Looking Left: {left_count}, "
    f"Looking Right: {right_count}, "
    f"No Face: {no_face_count}, "
    f"Multiple Persons: {multiple_count}. "
    f"Overall Risk Level: {risk}."
)

    print("=" * 50)
    print("Calling save_result()")
    print("=" * 50)

    save_result(
    student_name=student_name,
    domain=domain,
    difficulty=difficulty,
    score=score,
    total=total,
    percentage=percentage,
    risk_level=risk,
    log_file=log_file
)

    print("=" * 50)
    print("save_result() completed")
    print("=" * 50)

    return render_template(
    "result.html",
    student_name=student_name,
    score=score,
    total=total,
    percentage=percentage,
    violations=violations,
    mobile_count=mobile_count,
    left_count=left_count,
    right_count=right_count,
    no_face_count=no_face_count,
    multiple_count=multiple_count,
    total_violations=total_violations,
    risk=risk,
    ai_summary=ai_summary
)
@app.route("/test_db")
def test_db():

    results = get_all_results()

    return str(results)
# =====================================================
# ADMIN DASHBOARD
# =====================================================

@app.route("/admin")
def admin_dashboard():

    search = request.args.get("search")

    if search:
        results = search_student(search)
    else:
        results = get_all_results()

    total_exams = get_total_exams()
    total_students = get_total_students()
    average_score = get_average_score()
    high_risk = get_high_risk_students()

    return render_template(
        "admin_dashboard.html",
        results=results,
        total_exams=total_exams,
        total_students=total_students,
        average_score=average_score,
        high_risk=high_risk
    )
# =====================================================
# EXPORT RESULTS TO PDF
# =====================================================

@app.route("/export_pdf")
def export_pdf():

    results = get_all_results()

    pdf_path = os.path.join(BASE_DIR, "exam_results_report.pdf")

    doc = SimpleDocTemplate(pdf_path)

    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>Student Assessment Portal Report</b>", styles["Title"]))

    story.append(Paragraph("<br/>", styles["Normal"]))

    for row in results:

        story.append(
            Paragraph(
                f"""
                <b>Student:</b> {row[1]}<br/>
                <b>Domain:</b> {row[2]}<br/>
                <b>Difficulty:</b> {row[3]}<br/>
                <b>Score:</b> {row[4]}/{row[5]}<br/>
                <b>Percentage:</b> {row[6]}%<br/>
                <b>Risk:</b> {row[7]}<br/>
                <b>Date:</b> {row[8]}<br/>
                <br/><br/>
                """,
                styles["Normal"]
            )
        )

    doc.build(story)

    return send_file(pdf_path, as_attachment=True)

# =====================================================
# RUN APP
# =====================================================

if __name__ == "__main__":
    app.run(debug=True)