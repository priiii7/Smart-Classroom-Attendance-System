import cv2

URL = "http://10.108.236.219:81/stream"

cap = cv2.VideoCapture(URL)

while True:
    ret, frame = cap.read()

    if not ret:
        break

    cv2.imshow("ESP32 Stream", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()