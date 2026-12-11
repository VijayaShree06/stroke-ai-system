import joblib
import os

MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "../../ai_models/stroke_prediction/saved_model/stroke_model.pkl"
)

model = joblib.load(MODEL_PATH)