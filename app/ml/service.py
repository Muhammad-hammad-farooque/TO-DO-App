import joblib
import os

MODEL_PATH = "models/task_category_v1.joblib"
TIME_MODEL_PATH = "models/time_estimator_v1.joblib"

class MLService:
    def __init__(self):
        self.model = None
        self.time_model = None
        
        if os.path.exists(MODEL_PATH):
            self.model = joblib.load(MODEL_PATH)
            print(f"✅ Loaded category model from {MODEL_PATH}")
        
        if os.path.exists(TIME_MODEL_PATH):
            self.time_model = joblib.load(TIME_MODEL_PATH)
            print(f"✅ Loaded time estimation model from {TIME_MODEL_PATH}")

    def predict_category(self, title: str) -> str:
        if self.model:
            prediction = self.model.predict([title])[0]
            return str(prediction)
        return "Uncategorized"

    def predict_time(self, title: str) -> int:
        if self.time_model:
            prediction = self.time_model.predict([title])[0]
            return int(round(prediction))
        return 0

# Singleton instance
ml_service = MLService()
