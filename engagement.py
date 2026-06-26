class EngagementCalculator:

    def __init__(self):

        self.emotion_weights = {

            "happy": 1.0,
            "surprise": 0.9,
            "neutral": 0.7,
            "sad": 0.4,
            "fear": 0.3,
            "angry": 0.2,
            "disgust": 0.1
        }

    def calculate(self, attention, emotion):

        attention_score = 1 if attention == "Attentive" else 0

        emotion_score = self.emotion_weights.get(emotion,0.5)

        engagement = (0.6*attention_score)+(0.4*emotion_score)

        return round(engagement*100,2)
