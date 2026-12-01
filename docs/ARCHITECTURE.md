# ShopSense Analytics Platform – System Architecture

## Layered System Diagram

```text
User
  │
  ▼
Executive Dashboard (Streamlit / Plotly)
  │
  ▼
FastAPI Layer (backend/api/main.py)
  │
  ├──► Sales Analytics (backend/analytics/data_loader.py)
  ├──► Forecasting (backend/services/forecast_service.py)
  ├──► Recommendation (backend/services/recommendation_service.py)
  └──► Vendor Intelligence (backend/services/executive_service.py)
  │
  ▼
Database & Model Registry (data/transactions_100k.csv, backend/models/, logs/system.log)
```

## Component Responsibilities
- **`backend/api/`:** REST endpoints, request validation, and router orchestration.
- **`backend/analytics/`:** Vectorized KPI computation (`data_loader.py`) and MAE validation (`validation.py`).
- **`backend/monitoring/`:** Drift monitoring (`model_monitor.py`) and file logging (`logger.py`).
- **`backend/services/`:** Business logic for executive KPIs, 30-step demand forecasting, and product recommendations.
- **`dashboard/`:** Executive KPI dashboard, Business Intelligence explorer, and Admin Portal.
