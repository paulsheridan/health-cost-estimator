# app/main.py
from fastapi import FastAPI

from app.inference import predict_cpts
from app.insurance import calculate_patient_cost
from app.models import EstimateRequest, EstimateResponse, ServiceProbability
from app.pricing import get_allowed_amount

app = FastAPI()


@app.post("/estimate", response_model=EstimateResponse)
def estimate_cost(request: EstimateRequest):

    inferred_services = predict_cpts(request)

    services_output = []
    deductible_remaining = request.deductible_remaining

    total_low = 0
    total_high = 0
    expected_total = 0

    for service in inferred_services:
        allowed = get_allowed_amount(request.facility_id, service["cpt"])

        patient_cost, deductible_remaining = calculate_patient_cost(
            service["cpt"],
            allowed,
            deductible_remaining,
            request.coinsurance,
            request.office_visit_copay,
        )

        probability = service["probability"]

        expected_total += probability * patient_cost
        total_high += patient_cost

        services_output.append(
            ServiceProbability(
                cpt=service["cpt"], probability=probability, patient_cost=patient_cost
            )
        )

    total_low = min(s.patient_cost for s in services_output) if services_output else 0

    return EstimateResponse(
        expected_cost=round(expected_total, 2),
        low=round(total_low, 2),
        high=round(total_high, 2),
        services=services_output,
    )
