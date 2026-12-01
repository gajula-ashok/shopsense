from fastapi import APIRouter
from backend.monitoring.logger import log
from backend.services.executive_service import executive_metrics

router = APIRouter()


@router.get("/executive")
def get_executive_metrics():
    log("GET /executive requested")
    return executive_metrics()
