# app/pricing.py
from app.data import PRICES


def get_allowed_amount(facility_id, cpt):
    return PRICES.get(facility_id, {}).get(cpt, 0)
