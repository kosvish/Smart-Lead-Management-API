from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from starlette import status
from database import get_db
from models import Company

from schemas import CompanyCreate, CompanyResponse, CompanyLeadResponse, CompanyDetailResponse

router = APIRouter()

@router.post('/', response_model=CompanyResponse)
def create_company(company: CompanyCreate, db: Session = Depends(get_db)):
    ex_company = db.scalar(select(Company).where(Company.name == company.name))
    if ex_company:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Company already exists")
    new_company = Company(**company.model_dump())
    db.add(new_company)
    try:
        db.commit()
        db.refresh(new_company)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Company already exists")
    return new_company

@router.get('/{company_id}', response_model=CompanyDetailResponse)
def get_company(company_id: int, db: Session = Depends(get_db)):
    company = db.scalar(select(Company).where(Company.id == company_id))
    if company is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Company not found")
    return company