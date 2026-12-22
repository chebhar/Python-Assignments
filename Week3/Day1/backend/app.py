from fastapi import FastAPI
from pydantic import BaseModel
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(project_root / "ingestion"))

from guardrails_handler import guarded_answer

app = FastAPI(
    title="Tamil Nadu Agriculture Schemes RAG API",
    description="API for querying Tamil Nadu Government Agriculture Schemes",
    version="1.0"
)


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "Tamil Nadu Agriculture Schemes RAG API is running"
    }


@app.post("/ask")
def ask_question(request: QuestionRequest):

    answer = guarded_answer(request.question)

    return {
        "question": request.question,
        "answer": answer
    }