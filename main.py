from fastapi import FastAPI

app = FastAPI(title="Smart Lead Management API")


@app.get("/")
def home():
    return {
        "message": "Smart Lead Management API",
        "status": "running"
    }