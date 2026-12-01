# ShopSense Deployment Guide

## 1. Local Execution
```bash
git clone <repository-url>
cd ShopSense
pip install -r requirements.txt
python data/generate_large_dataset.py
uvicorn backend.api.main:app --reload --host 0.0.0.0 --port 8000
```
In a separate terminal, launch the Executive Dashboard:
```bash
streamlit run dashboard/executive_dashboard.py
```
Open Swagger UI at: `http://localhost:8000/docs`

## 2. Docker Deployment
```bash
docker-compose -f deployment/docker-compose.yml up --build
```
The FastAPI service will be available on `http://localhost:8000` with persistent `./logs` and `./data` volume mounts.
