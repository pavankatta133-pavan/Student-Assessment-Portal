import cv2
import mediapipe as mp
from ultralytics import YOLO
from violation_logger import log_violation, set_log_file
import os
import os
from datetime import datetime

# ======================================================
# INITIALIZE MEDIAPIPE
# ======================================================

mp_face_detection = mp.solutions.face_detection

face_detector = mp_face_detection.FaceDetection(
    model_selection=0,
    min_detection_confidence=0.6
)

mp_face_mesh = mp.solutions.face_mesh

face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

# ======================================================
# AUTO LOAD CURRENT EXAM LOG FILE
# ======================================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

current_log_file = os.path.join(BASE_DIR, "logs", "current_log.txt")

active_log = ""

# ======================================================
# LOAD YOLO MODEL
# ======================================================

print("Loading YOLOv8 Model...")

model = YOLO("yolov8n.pt")

print("YOLO Model Loaded Successfully")

# ======================================================
# START CAMERA
# ======================================================

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("❌ Cannot open webcam")
    exit()

# Webcam Resolution
frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

# If webcam returns 0, use default
if frame_width == 0:
    frame_width = 640

if frame_height == 0:
    frame_height = 480

print(f"Resolution : {frame_width} x {frame_height}")

# ======================================================
# RECORDINGS FOLDER
# ======================================================

recording_folder = os.path.join(BASE_DIR, "recordings")
os.makedirs(recording_folder, exist_ok=True)

video_file = os.path.join(
    recording_folder,
    f"exam_{datetime.now().strftime('%Y%m%d_%H%M%S')}.avi"
)

# ======================================================
# VIDEO WRITER
# ======================================================

fps = 20

fourcc = cv2.VideoWriter_fourcc(*"MJPG")

video_writer = cv2.VideoWriter(
    video_file,
    fourcc,
    fps,
    (frame_width, frame_height)
)

if not video_writer.isOpened():
    print("❌ Video Writer Failed")
    exit()

print("✅ Recording Started")
print(video_file)

if not cap.isOpened():
    print("Unable to Open Webcam")
    exit()

print("=" * 60)
print("AI PROCTORING SYSTEM STARTED")
print("=" * 60)
print("Press Q to Quit")

while True:

    success, frame = cap.read()

    if not success:
        break

    # =====================================================
    # CHECK IF A NEW EXAM STARTED
    # =====================================================

    if os.path.exists(current_log_file):

        with open(current_log_file, "r") as file:

            latest_log = file.read().strip()

        if latest_log != active_log:

            active_log = latest_log

            set_log_file(active_log)

            print("=" * 60)
            print("Switched to New Exam Log")
            print(active_log)
            print("=" * 60)

    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    #####################################################
    # FACE DETECTION
    #####################################################

    face_results = face_detector.process(rgb)

    face_count = 0

    if face_results.detections:
        face_count = len(face_results.detections)

    if face_count == 0:
        student_status = "No Face"
        log_violation("No Face Detected")

    elif face_count > 1:
        student_status = "Multiple Persons"
        log_violation("Multiple Persons Detected")

    else:
        student_status = "Verified"

    #####################################################
    # FACE MESH
    #####################################################

    mesh_results = face_mesh.process(rgb)

    eye_status = "Eyes Not Detected"

    head_direction = "Looking Forward"

    if mesh_results.multi_face_landmarks:

        face = mesh_results.multi_face_landmarks[0]

        h, w, _ = frame.shape

        #################################################
        # EYE TRACKING
        #################################################

        left_eye = face.landmark[468]
        right_eye = face.landmark[473]

        lx = int(left_eye.x * w)
        ly = int(left_eye.y * h)

        rx = int(right_eye.x * w)
        ry = int(right_eye.y * h)

        cv2.circle(frame, (lx, ly), 4, (0, 255, 0), -1)
        cv2.circle(frame, (rx, ry), 4, (0, 255, 0), -1)

        eye_status = "Eyes Detected"

        #################################################
        # HEAD POSE
        #################################################

        nose = face.landmark[1]

        left_face = face.landmark[234]
        right_face = face.landmark[454]

        nose_x = int(nose.x * w)

        nose_y = int(nose.y * h)

        left_x = int(left_face.x * w)

        right_x = int(right_face.x * w)

        center = (left_x + right_x) // 2

        if nose_x < center - 25:

            head_direction = "Looking Left"

            log_violation("Looking Left")

        elif nose_x > center + 25:

            head_direction = "Looking Right"

            log_violation("Looking Right")

        else:

            head_direction = "Looking Forward"

        cv2.circle(frame, (nose_x, nose_y), 5, (255, 0, 0), -1)

    #####################################################
    # MOBILE DETECTION
    #####################################################

    results = model(frame)

    phone_detected = False

    for box in results[0].boxes:

        class_id = int(box.cls[0])

        class_name = model.names[class_id]

        if class_name == "cell phone":

            phone_detected = True

            log_violation("Mobile Phone Detected")

    annotated_frame = results[0].plot()

    #####################################################
    # PHONE STATUS
    #####################################################

    if phone_detected:
        phone_status = "Mobile Detected"
    else:
        phone_status = "No Mobile"

    #####################################################
    # DISPLAY DASHBOARD
    #####################################################

    cv2.rectangle(
        annotated_frame,
        (10, 10),
        (430, 230),
        (255, 255, 255),
        -1
    )

    cv2.putText(
        annotated_frame,
        "AI PROCTORING SYSTEM",
        (20, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 0, 0),
        2
    )

    cv2.putText(
        annotated_frame,
        f"Student : {student_status}",
        (20, 70),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 0, 0),
        2
    )

    cv2.putText(
        annotated_frame,
        f"Faces : {face_count}",
        (20, 100),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 0, 0),
        2
    )

    cv2.putText(
        annotated_frame,
        f"Eyes : {eye_status}",
        (20, 130),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 0, 0),
        2
    )

    cv2.putText(
        annotated_frame,
        f"Head : {head_direction}",
        (20, 160),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 0, 0),
        2
    )

    if phone_detected:
        phone_color = (0, 0, 255)
    else:
        phone_color = (0, 150, 0)

    cv2.putText(
        annotated_frame,
        f"Phone : {phone_status}",
        (20, 190),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        phone_color,
        2
    )

      #####################################################
    # SAVE FRAME TO VIDEO
    #####################################################

    video_writer.write(annotated_frame)

    #####################################################
    # SHOW WINDOW
    #####################################################

    cv2.imshow(
        "AI Proctoring System",
        annotated_frame
    )

    #####################################################
    # EXIT
    #####################################################

    key = cv2.waitKey(1)

    if key & 0xFF == ord("q"):
        break

#########################################################
# RELEASE
#########################################################

print("Saving Video...")

video_writer.release()

cap.release()

cv2.destroyAllWindows()

print("✅ Video Saved")
print(video_file)

print("=" * 60)
print("AI PROCTORING STOPPED")
print("=" * 60)

print("Recording Saved Successfully")
print("Video File:", video_file)