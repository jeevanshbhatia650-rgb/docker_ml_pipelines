from pydantic import BaseModel, Field


class TabularRequest(BaseModel):
    features: list[float] = Field(..., min_length=4, max_length=32)


class TabularPrediction(BaseModel):
    label: int
    probability: float
