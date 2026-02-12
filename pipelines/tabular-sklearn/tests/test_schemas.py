from src.schemas import TabularRequest


def test_valid_features():
    req = TabularRequest(features=[0.1, 0.2, 0.3, 0.4])
    assert len(req.features) == 4
