from utils.llm import generate_health_recommendation


def generate_report(prediction_result, shap_result):

    report = generate_health_recommendation(
        prediction=prediction_result["stress_level"],
        confidence=prediction_result["confidence"],
        feature_importance=list(shap_result.keys())
    )

    return report

