import cv2
import mediapipe as mp

mp_face_mesh = mp.solutions.face_mesh

face_mesh = mp_face_mesh.FaceMesh(
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

cap = cv2.VideoCapture(0)

while True:

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = face_mesh.process(rgb)

    direction = "Looking Forward"

    if results.multi_face_landmarks:

        face = results.multi_face_landmarks[0]

        h, w, _ = frame.shape

        nose = face.landmark[1]

        left_face = face.landmark[234]

        right_face = face.landmark[454]

        nose_x = int(nose.x * w)
        nose_y = int(nose.y * h)

        left_x = int(left_face.x * w)
        right_x = int(right_face.x * w)

        center = (left_x + right_x) // 2

        if nose_x < center - 25:
            direction = "Looking Left"

        elif nose_x > center + 25:
            direction = "Looking Right"

        else:
            direction = "Looking Forward"

        cv2.circle(frame, (nose_x, nose_y), 6, (0, 255, 0), -1)

    cv2.putText(
        frame,
        direction,
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow("AI Proctoring - Head Pose", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()