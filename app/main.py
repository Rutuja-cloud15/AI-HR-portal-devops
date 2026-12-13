
from fastapi import FastAPI

app = FastAPI()
HOLIDAYS = ["2026-01-26 Republic Day", "2026-08-15 Independence Day"]

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/employee/{name}")
def employee(name: str):
    return {"name": name, "remaining_leaves": 12, "holidays": HOLIDAYS}

