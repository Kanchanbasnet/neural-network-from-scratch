from fastapi import APIRouter

from sql_agent.services.llm_service import generate_response

router = APIRouter(prefix="/chat", tags=["Chat"])

router = APIRouter()

@router.get('/chat')
def chat():
    return generate_response()