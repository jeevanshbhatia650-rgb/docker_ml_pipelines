import numpy as np
from src.preprocess import normalize_rgb
from src.export_onnx import validate_shape


def test_normalize_shape():
    img = np.zeros((224, 224, 3), dtype=np.uint8)
    out = normalize_rgb(img)
    assert out.shape == (3, 224, 224)
    assert validate_shape((1, *out.shape))
