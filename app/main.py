
from fastapi import FastAPI
from pydantic import BaseModel
from app.eva import ask_eva_ai

app = FastAPI()
<<<<<<< HEAD
HOLIDAYS = ["2026-01-26 Republic Day", "2026-08-15 Independence Day"]
=======

HOLIDAYS = ["2026-01-26 Republic Day", "2026-08015 Independence Day"]

class Question(BaseModel):
     prompt: str
>>>>>>> f5122fe (EVA Ai logic into app/eva)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/employee/{name}")
def employee(name: str):
<<<<<<< HEAD
    return {"name": name, "remaining_leaves": 12, "holidays": HOLIDAYS}
=======
     return {"name": name, "remaining_leaves": 12, "holidays": HOLIDAYS}
>>>>>>> f5122fe (EVA Ai logic into app/eva)

@app.post("/ask-eva")
def ask_eva(q: Question):
    return {"answer": ask_eva_ai(q.prompt)}
