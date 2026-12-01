from typing import List
from fastapi import APIRouter, Query
from pydantic import BaseModel
from backend.services.forecast_service import forecast

router = APIRouter()


class ForecastRequest(BaseModel):
    history: List[float]
    steps: int = 30


@router.post("/forecast")
def generate_forecast(payload: ForecastRequest):
    return {"forecast": forecast(payload.history, steps=payload.steps)}


@router.get("/forecast")
def generate_default_forecast(steps: int = Query(30, ge=1, le=90)):
    return {"forecast": forecast([100.0, 110.0, 120.0, 130.0, 140.0], steps=steps)}
