from fastapi import FastAPI
from routes import leads_router, companies_router

app = FastAPI(title="Smart Lead Management API")
app.include_router(leads_router, tags=["Leads"], prefix="/leads")
app.include_router(companies_router, tags=["Companies"], prefix="/companies")

@app.get("/")
def home():
    return {
        "message": "Smart Lead Management API",
        "status": "running"
    }