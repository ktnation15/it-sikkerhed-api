from pydantic import BaseModel, Field
from typing import Optional, Literal
from datetime import datetime
#    Pydantic-modeller der definerer dataskemaer for IT-sikkerheds tips, brugere og JWT tokens, som bruges til data validering og dokumentation i FastAPI.
class ITSikkerhedBase(BaseModel):
    title: str
    description: str
    severity: Literal["low", "medium", "high", "critical"]
    category: Optional[str] = None
#    Model til oprettelse af IT-sikkerheds tip, der arver fra ITSikkerhedBase og bruges til inputvalidering ved oprettelse og opdatering.
class ITSikkerhedCreate(ITSikkerhedBase):
    pass
#    Model til IT-sikkerheds tip, der inkluderer ID og oprettelsestid, og bruges til output og dokumentation.
class ITSikkerhed(ITSikkerhedBase):
    id: int
    created_at: str
#    Model til brugerdata, der inkluderer ID, admin-status, aktiv-status og oprettelsestid, og bruges til output og dokumentation.
class UserBase(BaseModel):
    username: str
#    Model til oprettelse af bruger, der arver fra UserBase og inkluderer password, og bruges til inputvalidering ved brugeroprettelse.
class UserCreate(UserBase):
    password: str
#    Model til brugerdata, der inkluderer ID, admin-status, aktiv-status og oprettelsestid, og bruges til output og dokumentation.
class User(UserBase):
    id: int
    is_admin: bool
    is_active: bool
    created_at: str
#    Model til JWT token, der inkluderer access_token og token_type, og bruges til output og dokumentation.
class Token(BaseModel):
    access_token: str
    token_type: str
#    Model til data indeholdt i JWT token, der inkluderer username, og bruges til validering af token data.
class TokenData(BaseModel):
    username: Optional[str] = None
