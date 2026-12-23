from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from schemas import LeadResponse, LeadCreate, LeadUpdate
from services import create_lead as create_lead_service, get_leads as get_leads_service, get_lead_by_id, \
    update_lead as update_lead_service, delete_lead as delete_lead_service
from database import get_db

router = APIRouter()


@router.get("/", response_model=list[LeadResponse])
def get_leads():
    leads = get_leads_service()
    return leads


@router.get('/check-db')
def check_db(db: Session = Depends(get_db)):
    query = db.execute(text("SELECT 1")).scalar_one()
    return {
        'result': query
    }


@router.post("/", response_model=LeadResponse)
def create_lead(lead: LeadCreate):
    created_lead = create_lead_service(lead.model_dump())
    return created_lead


@router.get("/{lead_id}", response_model=LeadResponse)
def get_lead(lead_id: int):
    lead = get_lead_by_id(lead_id)
    if lead is None:
        raise HTTPException(status_code=404, detail="Lead not found")
    return lead


@router.patch("/{lead_id}", response_model=LeadResponse)
def update_lead(lead_id: int, lead: LeadUpdate):
    lead = lead.model_dump(exclude_unset=True)
    lead = update_lead_service(lead_id, lead)
    if lead is None:
        raise HTTPException(status_code=404, detail="Lead not found")
    return lead


@router.delete("/{lead_id}", status_code=204)
def delete_lead(lead_id: int):
    status = delete_lead_service(lead_id)
    if status:
        return
    raise HTTPException(status_code=404, detail="Lead not found")
