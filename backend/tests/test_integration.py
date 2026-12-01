from fastapi.testclient import TestClient
from backend.api.main import app

client = TestClient(app)


def test_system_status():
    res = client.get("/system-status")
    assert res.status_code == 200
    data = res.json()
    for key in ["MLFlow", "FastAPI", "Forecast Model", "Recommendation Engine", "Dashboard", "Documentation"]:
        assert key in data


def test_executive_endpoint():
    res = client.get("/executive")
    assert res.status_code == 200
    data = res.json()
    assert data["revenue"] > 0
    assert data["average_sales"] > 0
    assert isinstance(data["top_vendor"], int)
