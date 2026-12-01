# ShopSense API Documentation

Interactive Swagger UI is available at: `http://localhost:8000/docs`

## Endpoints

### 1. `GET /executive`
Returns executive marketplace KPIs computed over `data/transactions_100k.csv`.

**Sample Response (`200 OK`):**
```json
{
  "revenue": 255503327.0,
  "average_sales": 2555.03327,
  "top_vendor": 371
}
```

### 2. `GET /system-status`
Returns system integration, analytical validation, performance, UAT, and deployment status.

**Sample Response (`200 OK`):**
```json
{
  "MLFlow": "OK",
  "FastAPI": "OK",
  "Forecast Model": "Active",
  "Recommendation Engine": "Active",
  "Dashboard": "OK",
  "Documentation": "COMPLETE",
  "Analytical Validation": {
    "Forecast MAE": 221.43,
    "Model Health": "HEALTHY"
  },
  "Performance Testing": {
    "Transactions": "100,000+",
    "Load Test": "PASSED"
  },
  "User Acceptance": {
    "Admin Satisfaction": "89%",
    "Vendor Satisfaction": "88%"
  },
  "Deployment": {
    "Docker": "ACTIVE",
    "Swagger": "ACTIVE",
    "Version": "1.0"
  }
}
```

### 3. `GET /sales`
Returns total transaction count, total revenue, and average sales.

### 4. `GET /forecast` & `POST /forecast`
- `GET /forecast?steps=30`: Returns a 30-step default demand forecast.
- `POST /forecast`: Accepts `{"history": [100, 110, 120], "steps": 30}` and returns `{"forecast": [...]}`.

### 5. `GET /recommendations/{product_id}`
- `GET /recommendations/1001?top_n=5`: Returns `{"product_id": 1001, "recommendations": [...]}`.
