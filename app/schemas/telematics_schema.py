from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class TelematicsBase(BaseModel):
    latitude: float = Field(..., description="Latitude value")
    longitude: float = Field(..., description="Longitude value")
    speed: float = Field(..., description="Vehicle speed")
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class TelematicsResponse(BaseModel):
    success: bool
    message: str
    data: Optional[dict] = None
