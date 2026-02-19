from pydantic import BaseModel, Field
from typing import Optional, Literal
from datetime import datetime

class ITSikkerhedBase(BaseModel):
    title: str
    description: str
    severity: Literal["low", "medium", "high", "critical"]
    category: Optional[str] = None

class ITSikkerhedCreate(ITSikkerhedBase):
    pass

class ITSikkerhed(ITSikkerhedBase):
    id: int
    created_at: str
