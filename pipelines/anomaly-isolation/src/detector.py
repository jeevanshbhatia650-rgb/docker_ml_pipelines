import numpy as np


def detect_zscore(values: list[float], threshold: float = 2.5) -> tuple[list[int], float]:
    arr = np.asarray(values, dtype=np.float64)
    std = float(np.std(arr))
    if std == 0.0:
        return [], 0.0
    z = np.abs((arr - np.mean(arr)) / std)
    indices = [int(i) for i in np.where(z >= threshold)[0]]
    return indices, round(float(np.max(z)), 4)
