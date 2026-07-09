import pandas as pd
import shap
import numpy as np

from utils.model_loader import load_prediction_model

# Load model only once
model = load_prediction_model()

# Create SHAP explainer
explainer = shap.TreeExplainer(model)


def explain_prediction(
    heart_rate,
    temperature,
    respiration_rate
):
    """
    Generate SHAP explanation for a single prediction.
    """

    sample = pd.DataFrame({
        "HeartRate": [heart_rate],
        "Temperature": [temperature],
        "RespirationRate": [respiration_rate]
    })

    # SHAP values
    shap_values = explainer.shap_values(sample)

    # Predicted class
    predicted_class = model.predict(sample)[0]

    # SHAP values for predicted class
    values = shap_values[0, :, predicted_class]

    feature_importance = {
    feature: float(round(abs(value), 3))
    for feature, value in zip(sample.columns, values)
}

    # Sort from highest impact to lowest
    feature_importance = dict(
        sorted(
            feature_importance.items(),
            key=lambda x: x[1],
            reverse=True
        )
    )

    return feature_importance