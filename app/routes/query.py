from fastapi import APIRouter
from pydantic import BaseModel
from app.services import rag_service

router = APIRouter()


class QueryRequest(BaseModel):
    question: str


@router.post("/query")
def ask_question(body: QueryRequest):
    return rag_service.answer_question(body.question)
