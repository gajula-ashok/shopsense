from typing import Dict, Any
from backend.analytics.data_loader import load_transactions, revenue_kpi, avg_sales, top_vendor


def executive_metrics() -> Dict[str, Any]:
    df = load_transactions()
    return {
        "revenue": revenue_kpi(df),
        "average_sales": avg_sales(df),
        "top_vendor": top_vendor(df),
    }
