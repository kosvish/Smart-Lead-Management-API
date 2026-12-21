from pydantic import BaseModel, EmailStr


class LeadBase(BaseModel):
    name: str
    email: EmailStr
    source: str


class LeadCreate(LeadBase):
    pass


class LeadResponse(LeadBase):
    id: int

class LeadUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    source: str | None = None
