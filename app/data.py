# app/data.py

# Mock CPT probability "models"
CPT_MODELS = {
    "99213": {
        "base": 0.4,
        "weights": {
            "symptom_chest_pain": 0.3,
            "symptom_shortness_breath": 0.2,
            "provider_specialty_primary_care": 0.3,
        },
    },
    "93000": {
        "base": 0.1,
        "weights": {
            "symptom_chest_pain": 0.4,
            "symptom_shortness_breath": 0.3,
        },
    },
}

# Mock pricing database
PRICES = {"CLINIC_123": {"99213": 130, "93000": 90}}

OFFICE_VISIT_CPTS = {"99213"}
