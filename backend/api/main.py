from fastapi import FastAPI
from backend.api.routes.sales_api import router as sales_router
from backend.api.routes.forecast_api import router as forecast_router
from backend.api.routes.recommendation_api import router as recommendation_router
from backend.api.routes.admin_api import router as admin_router
from backend.api.routes.executive_api import router as executive_router

app = FastAPI(
    title="ShopSense Analytics Platform",
    version="1.0.0",
    description="Production Retail Marketplace Analytics Platform",
)

app.include_router(sales_router)
app.include_router(forecast_router)
app.include_router(recommendation_router)
app.include_router(admin_router)
app.include_router(executive_router)


@app.get("/")
def root():
    return {"status": "ok", "service": "ShopSense Analytics Platform", "version": "1.0.0"}
