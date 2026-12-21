from fastapi import FastAPI
from routes import leads_router

app = FastAPI(title="Smart Lead Management API")
app.include_router(leads_router, tags=["Leads"], prefix="/leads")

@app.get("/")
def home():
    return {
        "message": "Smart Lead Management API",
        "status": "running"
    }