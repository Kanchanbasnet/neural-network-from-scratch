from fastapi import APIRouter, HTTPException

from sql_agent.api.controllers.chat_controller import handle_chat
from sql_agent.schemas.chat import ChatRequest, ChatResponse

router = APIRouter(prefix="/chat", tags=["Chat"])

router = APIRouter()

@router.post('/', response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        return handle_chat(request.question)
    
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    
    except Exception:
        raise HTTPException(status_code=500, detail="Something went wrong !!!!")
        