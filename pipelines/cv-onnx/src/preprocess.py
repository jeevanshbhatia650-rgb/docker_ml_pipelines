import numpy as np

IMAGENET_MEAN = np.array([0.485, 0.456, 0.406], dtype=np.float32)
IMAGENET_STD = np.array([0.229, 0.224, 0.225], dtype=np.float32)


def normalize_rgb(arr: np.ndarray) -> np.ndarray:
    """Scale uint8 HWC image to CHW float32 normalized tensor."""
    scaled = arr.astype(np.float32) / 255.0
    normed = (scaled - IMAGENET_MEAN) / IMAGENET_STD
    return np.transpose(normed, (2, 0, 1))
