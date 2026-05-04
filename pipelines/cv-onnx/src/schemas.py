from pydantic import BaseModel


class VisionStats(BaseModel):
    width: int
    height: int
    mean_rgb: list[float]
