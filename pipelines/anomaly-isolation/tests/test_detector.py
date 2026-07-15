from src.detector import detect_zscore


def test_detects_spike():
    vals = [10.0, 10.2, 9.9, 10.1, 10.0, 10.1, 9.8, 10.0, 45.0]
    idxs, max_z = detect_zscore(vals, threshold=2.0)
    assert 8 in idxs
    assert max_z > 2.0
