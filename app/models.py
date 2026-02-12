# app/models.py
from typing import List

from pydantic import BaseModel


class ServiceProbability(BaseModel):
    cpt: str
    probability: float
    patient_cost: float


class EstimateRequest(BaseModel):
    age_band: int
    sex: str
    provider_specialty: str
    care_setting: str

    symptom_chest_pain: bool = False
    symptom_shortness_breath: bool = False
    symptom_fever: bool = False

    facility_id: str
    deductible_remaining: float
    oop_remaining: float
    coinsurance: float
    office_visit_copay: float


class EstimateResponse(BaseModel):
    expected_cost: float
    low: float
    high: float
    services: List[ServiceProbability]
