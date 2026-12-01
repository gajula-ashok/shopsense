from fastapi import APIRouter, Query
from backend.services.recommendation_service import recommend

router = APIRouter()


@router.get("/recommendations/{product_id}")
def get_recommendations(product_id: int, top_n: int = Query(5, ge=1, le=20)):
    return {"product_id": product_id, "recommendations": recommend(product_id, top_n=top_n)}
