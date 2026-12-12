
from fastapi import FastAPI

app = FastAPI(title = "EVA HR Portal")

@app.get("/health")
def health():
     return {"status": "ok"}

@app.get("/leave-balance")
def leave_balance(user: str = "Rutuja"):
     return {"user": user, "remaining_leaves": 12}

@app.get("/holidays")
def holidays():
     return {"holidays": ["2026-01-26 Republic Day", "2026-08-15 Independence Day"] }

