from fer import FER
import cv2

class EmotionDetector:

    def __init__(self):
        self.detector = FER(mtcnn=True)
        self.last_emotion = "neutral"

    def detect_emotion(self, frame):

        try:
            result = self.detector.detect_emotions(frame)

            if len(result) == 0:
                return self.last_emotion

            emotions = result[0]["emotions"]

            print("Emotion scores:", emotions)

            emotion = max(emotions, key=emotions.get)

            self.last_emotion = emotion

            return emotion

        except Exception as e:
            print("Emotion error:", e)
            return self.last_emotion

