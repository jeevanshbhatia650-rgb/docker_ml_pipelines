from pydantic import BaseModel, Field


class MetricSeries(BaseModel):
    values: list[float] = Field(..., min_length=5)
    z_threshold: float = 2.5


class AnomalyReport(BaseModel):
    anomaly_indices: list[int]
    max_z: float
