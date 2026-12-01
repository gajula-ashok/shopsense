from backend.services.forecast_service import forecast


def test_forecast_length():
    result = forecast([1, 2, 3, 4, 5])
    assert len(result) == 30
