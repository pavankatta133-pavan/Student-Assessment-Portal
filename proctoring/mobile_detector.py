import cv2
from ultralytics import YOLO
from violation_logger import log_violation

# Load YOLOv8 model
model = YOLO("yolov8n.pt")

cap = cv2.VideoCapture(0)

print("Press Q to Quit")

while True:

    success, frame = cap.read()

    if not success:
        break

    results = model(frame)
    for box in results[0].boxes:
     class_id = int(box.cls[0])
     confidence = float(box.conf[0])
    print(model.names[class_id], confidence)

    annotated_frame = results[0].plot()

    phone_detected = False

    for box in results[0].boxes:

        class_id = int(box.cls[0])

        class_name = model.names[class_id]

        if class_name == "cell phone":

            phone_detected = True

    if phone_detected:

        log_violation("Mobile Phone Detected")

    cv2.putText(
        annotated_frame,
        "WARNING : Mobile Phone Detected",
        (20,40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0,0,255),
        2
    )

    cv2.imshow("AI Proctoring - Mobile Detection", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()