import cv2
import mediapipe as mp

# Initialize MediaPipe
mp_face_detection = mp.solutions.face_detection
mp_drawing = mp.solutions.drawing_utils

face_detection = mp_face_detection.FaceDetection(
    model_selection=0,
    min_detection_confidence=0.6
)

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Unable to access webcam.")
    exit()

print("Press Q to Quit")

while True:

    success, frame = cap.read()

    if not success:
        break

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = face_detection.process(rgb)

    face_count = 0

    if results.detections:

        face_count = len(results.detections)

        for detection in results.detections:

            mp_drawing.draw_detection(frame, detection)

    if face_count == 0:

        message = "WARNING : No Face Detected"
        color = (0, 0, 255)

    elif face_count == 1:

        message = "Student Verified"
        color = (0, 255, 0)

    else:

        message = "ALERT : Multiple Persons"
        color = (0, 0, 255)

    cv2.putText(
        frame,
        message,
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        color,
        2
    )

    cv2.putText(
        frame,
        f"Faces : {face_count}",
        (20, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        color,
        2
    )

    cv2.imshow("AI Proctoring - Face Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()