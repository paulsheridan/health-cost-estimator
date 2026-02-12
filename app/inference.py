# app/inference.py
from app.data import CPT_MODELS


def sigmoid(x):
    import math

    return 1 / (1 + math.exp(-x))


def predict_cpts(request):
    results = []

    for cpt, model in CPT_MODELS.items():
        score = model["base"]

        for feature, weight in model["weights"].items():
            if feature.startswith("provider_specialty"):
                if request.provider_specialty in feature:
                    score += weight
            elif getattr(request, feature, False):
                score += weight

        probability = sigmoid(score)

        if probability > 0.15:
            results.append({"cpt": cpt, "probability": round(probability, 2)})

    return results
