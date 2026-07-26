# 🎓 AI-Powered Student Assessment Portal with Online Proctoring

An AI-powered online examination system that conducts secure assessments using real-time AI proctoring. The system automatically monitors students during exams, detects suspicious activities, calculates scores, assesses risk levels, stores results in a SQLite database, and generates PDF reports.

---

# 📌 Project Overview

The Student Assessment Portal is designed to conduct online examinations securely while reducing the need for manual invigilation. The application uses Artificial Intelligence and Computer Vision techniques to monitor students throughout the examination and detect suspicious behavior.

The system includes:

- AI Question Selection
- Online Examination
- AI Proctoring
- Automatic Evaluation
- Risk Assessment
- SQLite Database Integration
- PDF Report Generation

---

# 🚀 Features

## Student Module

- Student Login
- Domain Selection
- Difficulty Selection
- AI Question Selection
- Online Examination
- Countdown Timer
- Automatic Submission
- Result Generation

---

## AI Proctoring Module

The system continuously monitors the student using a webcam.

### Face Detection
Detects whether the student's face is visible throughout the examination.

### Head Pose Detection
Detects:

- Looking Left
- Looking Right
- Looking Forward

### Mobile Phone Detection
Uses the YOLOv8 object detection model to identify mobile phone usage during the exam.

### Multiple Person Detection
Detects if more than one person appears in front of the camera.

### No Face Detection
Detects when the student's face is no longer visible.

### Violation Logging
Every suspicious activity is recorded with a timestamp.

Example:

```
Time                     Violation

2026-07-22 16:36:43      Looking Right
2026-07-22 16:36:46      Mobile Phone Detected
2026-07-22 17:00:44      Multiple Persons Detected
```

---

## Result Module

After exam completion the system provides:

- Score
- Percentage
- Violation Count
- AI Summary
- Risk Level

Risk Levels:

- LOW
- MEDIUM
- HIGH

---

## Admin Module

- View Exam Results
- Search Students
- View AI Summary
- View Risk Level
- Export Results to PDF

---

# 🧠 AI Technologies Used

## MediaPipe

Used for:

- Face Detection
- Face Mesh
- Head Pose Detection

---

## YOLOv8

Used for:

- Mobile Phone Detection

---

## SQLite

Stores:

- Student Details
- Exam Results
- Scores
- Risk Levels
- Log File Paths

---

# 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Backend Development |
| Flask | Web Framework |
| HTML | Frontend |
| CSS | Styling |
| JavaScript | Client-side Interaction |
| SQLite | Database |
| Pandas | Data Processing |
| MediaPipe | Face & Head Detection |
| YOLOv8 | Object Detection |
| OpenCV | Camera Processing |
| ReportLab | PDF Generation |

---

# 📂 Project Structure

```
StudentAssessmentPortal/
│
├── backend/
│   ├── app.py
│   ├── database.py
│   └── __init__.py
│
├── proctoring/
│   ├── proctor.py
│   ├── violation_logger.py
│   ├── phone_detector.py
│   └── ...
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── exam.html
│   ├── result.html
│   └── admin_dashboard.html
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── database/
│   └── student_assessment.db
│
├── data/
│   └── cleaned_questions.csv
│
├── logs/
│
├── requirements.txt
├── README.md
└── yolov8n.pt
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/pavankatta133-pavan/Student-Assessment-Portal.git
```

---

## Move into Project

```bash
cd StudentAssessmentPortal
```

---

## Create Virtual Environment

```bash
python -m venv myenv311
```

---

## Activate Virtual Environment

Windows

```bash
myenv311\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Flask Application

```bash
python -m backend.app
```

---

## Start AI Proctoring

Open another terminal.

```bash
python proctoring/proctor.py
```

---

# 📊 Database

SQLite Database stores:

- Student Name
- Domain
- Difficulty
- Score
- Percentage
- Risk Level
- Exam Date
- Log File

---

# 📄 PDF Report

The Admin Dashboard allows exporting exam results as a PDF report containing:

- Student Information
- Score
- Percentage
- Risk Level
- Exam Date

---

# 🔐 AI Proctoring Workflow

```
Student Login
        │
        ▼
Start Examination
        │
        ▼
Camera Activated
        │
        ▼
Face Detection
        │
        ▼
Head Pose Detection
        │
        ▼
YOLO Mobile Detection
        │
        ▼
Violation Logging
        │
        ▼
Exam Submission
        │
        ▼
Score Calculation
        │
        ▼
Risk Assessment
        │
        ▼
Save to SQLite Database
        │
        ▼
Generate PDF Report
```

---

# 📸 Screenshots

Add screenshots of:

- Home Page
- Login Page
- Exam Page
- AI Proctoring Window
- Result Page
- Admin Dashboard
- PDF Report

---

# 🎯 Future Enhancements

- Cloud Database Integration
- Face Recognition Authentication
- Voice Detection
- Eye Gaze Tracking
- AI-Based Cheating Prediction
- Email Notifications
- Cloud Deployment

---

# 👨‍💻 Developer

**Pavan Siva**

AI/ML Developer

GitHub:
https://github.com/pavankatta133-pavan

---

# 📜 License

This project is developed for educational purposes and portfolio demonstration.