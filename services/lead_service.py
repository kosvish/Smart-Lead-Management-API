from schemas.leads import LeadUpdate

leads = []

def create_lead(data: dict):
    lead_id = len(leads) + 1
    lead = {
        "id": lead_id,
        **data
    }
    leads.append(lead)
    return lead

def get_leads():
    return leads

def get_lead_by_id(lead_id: int):
    leads_ = get_leads()
    for lead in leads_:
        if lead['id'] == lead_id:
            return lead
    return None

def update_lead(lead_id:int, lead_data: dict):
    for lead in leads:
        if lead['id'] == lead_id:
            for key, value in lead_data.items():
                lead[key] = value
            return lead
    return None

def delete_lead(lead_id:int):
    for lead in leads:
        if lead['id'] == lead_id:
            leads.remove(lead)
            return True
    return False