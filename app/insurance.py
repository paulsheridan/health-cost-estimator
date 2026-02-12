# app/insurance.py
from app.data import OFFICE_VISIT_CPTS


def calculate_patient_cost(
    cpt, allowed_amount, deductible_remaining, coinsurance, office_visit_copay
):
    if cpt in OFFICE_VISIT_CPTS:
        return office_visit_copay, deductible_remaining

    if deductible_remaining > 0:
        applied = min(allowed_amount, deductible_remaining)
        deductible_remaining -= applied
        return applied, deductible_remaining

    return allowed_amount * coinsurance, deductible_remaining
