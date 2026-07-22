import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "stress_model.pkl"
LABEL_ENCODER_PATH = BASE_DIR / "models" / "label_encoder.pkl"


def load_prediction_model():
    """Load the trained Random Forest model."""
    return joblib.load(MODEL_PATH)


def load_label_encoder():
    """Load the trained Label Encoder."""
    return joblib.load(LABEL_ENCODER_PATH)