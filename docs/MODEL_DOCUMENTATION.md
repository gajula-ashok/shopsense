# ShopSense Model Documentation

## 1. Demand Forecasting (`backend/services/forecast_service.py`)
- **Function:** `forecast(data, steps=30)`
- **Output:** 30-step forward demand projection list.

## 2. Product Recommendation (`backend/services/recommendation_service.py`)
- **Function:** `recommend(product_id, top_n=5)`
- **Output:** Non-empty list of recommended product IDs.

## 3. Vectorized KPIs (`backend/analytics/data_loader.py`)
- `revenue_kpi(df)`, `avg_sales(df)`, and `top_vendor(df)` operate directly on `transactions_100k.csv` using Pandas/NumPy vectorized operations.
