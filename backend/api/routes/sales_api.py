from fastapi import APIRouter
from backend.analytics.data_loader import load_transactions, revenue_kpi, avg_sales

router = APIRouter()


@router.get("/sales")
def get_sales_summary():
    df = load_transactions()
    return {
        "total_transactions": int(len(df)),
        "revenue": revenue_kpi(df),
        "average_sales": avg_sales(df),
    }
