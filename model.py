from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class WeatherUpload(BaseModel):
    timestamp: Optional[datetime] = None
    temperature: float = Field(..., ge=-100, le=60)
    pressure: float = Field(..., ge=300, le=1100)
    humidity: float = Field(..., ge=1, le=100)
    dewPoint: float
    heatIndex: float
