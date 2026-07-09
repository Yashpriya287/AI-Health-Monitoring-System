import pandas as pd

from utils.model_loader import (
    load_prediction_model,
    load_label_encoder
)

# Load once when the application starts
model = load_prediction_model()
label_encoder = load_label_encoder()


def predict_stress(
    heart_rate,
    temperature,
    respiration_rate
):
    """
    Predict stress level and confidence.
    """

    sample = pd.DataFrame({
        "HeartRate": [heart_rate],
        "Temperature": [temperature],
        "RespirationRate": [respiration_rate]
    })

    prediction = model.predict(sample)[0]

    confidence = float(
    model.predict_proba(sample).max() * 100
)

    stress_level = label_encoder.inverse_transform(
        [prediction]
    )[0]

    return {
        "stress_level": stress_level,
        "confidence": round(confidence, 2)
    }