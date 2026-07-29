import sqlite3
import os
from datetime import datetime

# =====================================================
# PROJECT PATH
# =====================================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DB_PATH = os.path.join(
    BASE_DIR,
    "database",
    "student_assessment.db"
)
print(BASE_DIR)
print(DB_PATH)


# =====================================================
# DATABASE CONNECTION
# =====================================================

def get_connection():
    return sqlite3.connect(DB_PATH)


# =====================================================
# CREATE TABLE
# =====================================================

def create_tables():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS exam_results(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        student_name TEXT NOT NULL,

        domain TEXT NOT NULL,

        difficulty TEXT NOT NULL,

        score INTEGER NOT NULL,

        total INTEGER NOT NULL,

        percentage REAL NOT NULL,

        risk_level TEXT NOT NULL,

        exam_date TEXT NOT NULL,

        log_file TEXT,

        video_file TEXT

    )
    """)

    # ==========================================
    # ADD video_file COLUMN IF NOT EXISTS
    # ==========================================

    cursor.execute("PRAGMA table_info(exam_results)")
    columns = [column[1] for column in cursor.fetchall()]

    if "video_file" not in columns:
        cursor.execute(
            "ALTER TABLE exam_results ADD COLUMN video_file TEXT"
        )

    conn.commit()
    conn.close()

    print("Database Ready")


# =====================================================
# SAVE RESULT
# =====================================================

def save_result(
    student_name,
    domain,
    difficulty,
    score,
    total,
    percentage,
    risk_level,
    log_file,
    video_file=""
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO exam_results(
            student_name,
            domain,
            difficulty,
            score,
            total,
            percentage,
            risk_level,
            exam_date,
            log_file,
            video_file
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        student_name,
        domain,
        difficulty,
        score,
        total,
        percentage,
        risk_level,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        log_file,
        video_file
    ))

    conn.commit()
    conn.close()

    print("=" * 50)
    print("Result Saved Successfully")
    print("=" * 50)
# =====================================================
# GET ALL RESULTS
# =====================================================


def get_all_results():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM exam_results
        ORDER BY exam_date DESC
    """)

    results = cursor.fetchall()

    conn.close()

    return results
# =====================================================
# DASHBOARD STATISTICS
# =====================================================

def get_total_exams():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM exam_results")

    total = cursor.fetchone()[0]

    conn.close()

    return total


def get_total_students():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(DISTINCT student_name) FROM exam_results")

    total = cursor.fetchone()[0]

    conn.close()

    return total


def get_average_score():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT AVG(percentage) FROM exam_results")

    avg = cursor.fetchone()[0]

    conn.close()

    return round(avg if avg else 0, 2)


def get_high_risk_students():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM exam_results
        WHERE risk_level='HIGH'
    """)

    total = cursor.fetchone()[0]

    conn.close()

    return total
# =====================================================
# SEARCH STUDENT
# =====================================================

def search_student(student_name):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""

        SELECT *

        FROM exam_results

        WHERE student_name LIKE ?

        ORDER BY exam_date DESC

    """, ('%' + student_name + '%',))

    results = cursor.fetchall()

    conn.close()

    return results
# =====================================================
# MAIN
# =====================================================

if __name__ == "__main__":
    create_tables()