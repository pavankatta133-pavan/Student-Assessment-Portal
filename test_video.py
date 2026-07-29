import cv2

video = cv2.VideoCapture("recordings/exam_20260728_172628.avi")

if not video.isOpened():
    print("❌ Unable to open video")
    exit()

while True:
    ret, frame = video.read()

    if not ret:
        print("End of video")
        break

    cv2.imshow("Recorded Video", frame)

    if cv2.waitKey(30) & 0xFF == ord("q"):
        break

video.release()
cv2.destroyAllWindows()