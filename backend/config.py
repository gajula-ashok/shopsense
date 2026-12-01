import os


class Config:
    PROJECT_NAME = "ShopSense"
    VERSION = "1.0.0"
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///shopsense.db")
    FORECAST_MODEL = "backend/models/forecast.pkl"
    RECOMMENDER_MODEL = "backend/models/recommender.pkl"
    MAX_RECORDS = 100000


config = Config()
