from pydantic import BaseModel, EmailStr
from typing import Optional


class LeadRequest(BaseModel):
    name: str
    email: EmailStr
    company: Optional[str] = None
    message: str
    source: Optional[str] = "Website Form"