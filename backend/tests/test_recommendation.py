from backend.services.recommendation_service import recommend


def test_recommend_non_empty():
    result = recommend(1001)
    assert len(result) > 0
