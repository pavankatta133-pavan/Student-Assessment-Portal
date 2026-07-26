import cv2
import mediapipe as mp

# Initialize Face Mesh
mp_face_mesh = mp.solutions.face_mesh

face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

cap = cv2.VideoCapture(0)

while True:

    success, frame = cap.read()

    if not success:
        break

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = face_mesh.process(rgb)

    if results.multi_face_landmarks:

        for face_landmarks in results.multi_face_landmarks:

            h, w, _ = frame.shape

            # Left Eye Center
            left_eye = face_landmarks.landmark[468]

            # Right Eye Center
            right_eye = face_landmarks.landmark[473]

            lx = int(left_eye.x * w)
            ly = int(left_eye.y * h)

            rx = int(right_eye.x * w)
            ry = int(right_eye.y * h)

            cv2.circle(frame, (lx, ly), 5, (0,255,0), -1)
            cv2.circle(frame, (rx, ry), 5, (0,255,0), -1)

            cv2.putText(
                frame,
                "Eyes Detected",
                (20,40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,255,0),
                2
            )

    cv2.imshow("AI Proctoring - Eye Tracking", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()