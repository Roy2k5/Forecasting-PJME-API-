from typing import Optional

from pydantic import BaseModel


class DataSchema(BaseModel):
    dayofyear: float
    hour: float
    dayofweek: float
    quarter: float
    month: float
    year: float
    lag1: Optional[float]
    lag2: Optional[float]
    lag3: Optional[float]
