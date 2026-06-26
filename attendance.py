import cv2
import os
import numpy as np
from datetime import datetime

class AttendanceSystem:

    def __init__(self, dataset_path="attendance/student_images"):

        self.dataset_path = dataset_path
        self.labels = {}
        self.label_ids = {}
        self.current_id = 0
        self.marked = set()

        self.file = "attendance.csv"

        # Create file if not exists
        if not os.path.exists(self.file):
            with open(self.file, "w") as f:
                f.write("Name,Time\n")

        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        )

        self.recognizer = cv2.face.LBPHFaceRecognizer_create()

        self.train_model()

    # ================= TRAIN =================
    def train_model(self):

        faces = []
        labels = []

        print("🔹 Loading dataset...")

        for person_name in os.listdir(self.dataset_path):

            person_path = os.path.join(self.dataset_path, person_name)

            if not os.path.isdir(person_path):
                continue

            print("Processing:", person_name)

            if person_name not in self.label_ids:
                self.label_ids[person_name] = self.current_id
                self.labels[self.current_id] = person_name
                self.current_id += 1

            for image_name in os.listdir(person_path):

                image_path = os.path.join(person_path, image_name)

                img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

                if img is None:
                    continue

                faces_detected = self.face_cascade.detectMultiScale(img, 1.3, 5)

                if len(faces_detected) == 0:
                    faces.append(img)
                    labels.append(self.label_ids[person_name])
                else:
                    for (x, y, w, h) in faces_detected:
                        roi = img[y:y+h, x:x+w]
                        faces.append(roi)
                        labels.append(self.label_ids[person_name])

        if len(faces) == 0:
            print("❌ No training data found")
            return

        self.recognizer.train(faces, np.array(labels))

        print("✅ Training complete")
        print("Labels:", self.labels)

    # ================= SAVE ATTENDANCE =================
    def mark_attendance(self, name):

        if name in self.marked:
            return

        now = datetime.now()
        datetime_str = now.strftime("%Y-%m-%d %H:%M:%S")

        with open(self.file, "a") as f:
            f.write(f"{name},{datetime_str}\n")

        print("✅ Attendance Saved:", name)

        self.marked.add(name)

    # ================= RECOGNITION =================
    def recognize_student(self, frame):

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)

        recognized = []

        for (x, y, w, h) in faces:

            roi = gray[y:y+h, x:x+w]

            label, confidence = self.recognizer.predict(roi)

            if confidence < 90:

                name = self.labels.get(label, "Unknown")

                self.mark_attendance(name)

                recognized.append(name)

                cv2.rectangle(frame, (x,y), (x+w,y+h), (0,255,0), 2)
                cv2.putText(frame, name, (x, y-10),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.8, (0,255,0), 2)

            else:
                cv2.rectangle(frame, (x,y), (x+w,y+h), (0,0,255), 2)
                cv2.putText(frame, "Unknown", (x, y-10),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.8, (0,0,255), 2)

        return recognized

