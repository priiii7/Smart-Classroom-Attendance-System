import cv2
import time
import urllib.request
import numpy as np
import os
from datetime import datetime

from attendance.attendance import AttendanceSystem
from emotion.emotion import EmotionDetector
from attention.attention import AttentionDetector
from reports.engagement import EngagementCalculator

# =====================================================
# Initialize Modules
# =====================================================
attendance = AttendanceSystem()
emotion_detector = EmotionDetector()
attention_detector = AttentionDetector()
engagement_calculator = EngagementCalculator()

# =====================================================
# ESP32 CAMERA FOR PHASE 1
# =====================================================
esp32_url = "http://10.160.72.219/capture"

# =====================================================
# LAPTOP CAMERA FOR PHASE 2
# =====================================================
cam = cv2.VideoCapture(0)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

# =====================================================
# SETTINGS
# =====================================================
attendance_time = 60   # Phase 1 duration in seconds
start = time.time()

frame_count = 0
current_emotion = "neutral"
student = "Unknown"

# =====================================================
# CREATE CSV FILE
# =====================================================
if not os.path.exists("emotion_log.csv"):
    with open("emotion_log.csv", "w") as f:
        f.write("Name,Emotion,Score,Date,Time\n")

print("Smart Classroom Started...")

while True:

    elapsed = time.time() - start

    # =====================================================
    # PHASE 1 : ATTENDANCE MODE USING ESP32
    # =====================================================
    if elapsed < attendance_time:

        try:
            img_resp = urllib.request.urlopen(esp32_url, timeout=2)
            img_np = np.array(bytearray(img_resp.read()), dtype=np.uint8)
            frame = cv2.imdecode(img_np, cv2.IMREAD_COLOR)

            if frame is None:
                print("ESP32 Frame Error")
                continue

            students = attendance.recognize_student(frame)

            for s in students:
                student = s
                attendance.mark_attendance(s)

            remaining = int(attendance_time - elapsed)

            cv2.putText(
                frame,
                "Attendance Mode (ESP32)",
                (10, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                f"Time Left: {remaining}s",
                (10, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 0),
                2
            )

            cv2.imshow("Smart Classroom System", frame)

        except Exception as e:
            print("ESP32 Error:", e)
            continue

    # =====================================================
    # PHASE 2 : EMOTION + ATTENTION USING LAPTOP CAMERA
    # =====================================================
    else:

        ret, frame = cam.read()

        if not ret:
            print("Laptop Camera Error")
            continue

        frame_count += 1

        # Detect attention
        attention = attention_detector.detect_attention(frame)

        # Detect emotion every 10 frames
        if frame_count % 10 == 0:
            current_emotion = emotion_detector.detect_emotion(frame)

        # Calculate engagement
        score = engagement_calculator.calculate(
            attention,
            current_emotion
        )

        # Save log
        now = datetime.now()
        date_str = now.strftime("%Y-%m-%d")
        time_str = now.strftime("%H:%M:%S")

        with open("emotion_log.csv", "a") as f:
            f.write(
                f"{student},{current_emotion},{score},{date_str},{time_str}\n"
            )

        # Display
        cv2.putText(
            frame,
            "Emotion Mode (Laptop Camera)",
            (10, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 255),
            2
        )

        cv2.putText(
            frame,
            f"Student: {student}",
            (10, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )

        cv2.putText(
            frame,
            f"Emotion: {current_emotion}",
            (10, 120),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            f"Attention: {attention}",
            (10, 160),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 0, 0),
            2
        )

        cv2.putText(
            frame,
            f"Engagement: {score}%",
            (10, 200),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 0, 255),
            2
        )

        cv2.imshow("Smart Classroom System", frame)

    # =====================================================
    # EXIT
    # =====================================================
    if cv2.waitKey(1) == 27:
        break

# =====================================================
# CLEANUP
# =====================================================
cam.release()
cv2.destroyAllWindows()