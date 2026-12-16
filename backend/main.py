
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from backend.scanner import scan_message
from backend.database import (
    initialize_database,
    save_scan,
    get_scan_history,
    get_dashboard_stats
)

app = FastAPI(
    title="PhishShift Message Risk Scanner",
    description="Educational phishing message detection API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


class MessageRequest(BaseModel):
    message: str


@app.on_event("startup")
def startup():
    initialize_database()


@app.get("/")
def home():
    return {
        "project": "PhishShift Message Risk Scanner",
        "status": "Backend running successfully"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/scan")
def scan(request: MessageRequest):

    result = scan_message(request.message)

    save_scan(request.message, result)

    return result


@app.get("/stats")
def stats():
    return get_dashboard_stats()


@app.get("/history")
def history():
    return {
        "history": get_scan_history()
    }
