
import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "random_forest_model.pkl"

model = joblib.load(MODEL_PATH)


def predict_outcome(patient_data: dict):

    features = [
        "Fever",
        "Cough",
        "Fatigue",
        "Difficulty Breathing",
        "Age",
        "Gender",
        "Blood Pressure",
        "Cholesterol Level"
    ]

    input_data = [[patient_data[feature] for feature in features]]

    prediction = model.predict(input_data)[0]

    probability = model.predict_proba(input_data)[0].max()

    return {
        "predicted_class": int(prediction),
        "model_confidence": round(float(probability), 4)
    }
