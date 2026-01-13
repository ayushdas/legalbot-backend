from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # allow all for now (MVP)
    allow_methods=["*"],
    allow_headers=["*"],
)

class Query(BaseModel):
    question: str

@app.get("/")
def home():
    return {"message": "Legal Bot API is running"}

@app.post("/chat")
def chat(query: Query):
    # placeholder for RAG logic
    return {
        "answer": "This is informational guidance based on Indian law. Please consult a lawyer for advice."
    }
