from typing import List

from pydantic import BaseModel, ConfigDict, EmailStr


class CompanyCreate(BaseModel):
    name: str
    industry: str | None = None


class CompanyResponse(BaseModel):
    id: int
    name: str
    industry: str | None = None
    model_config = ConfigDict(from_attributes=True)


class CompanyLeadResponse(BaseModel):
    id: int
    name: str
    email: EmailStr | None = None
    status: str
    model_config = ConfigDict(from_attributes=True)


class CompanyDetailResponse(CompanyResponse):
    leads: list[CompanyLeadResponse]
