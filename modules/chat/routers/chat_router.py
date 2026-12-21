import logging
from core import database
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from uuid import UUID
from typing import Annotated, TypeAlias
from core.database import SessionLocal
from sqlalchemy.orm import Session
from ..services.chat_prompt import SYSTEM_PROMPT
from ..models.models_chat_messages import ChatMessages
from ..models.models_chat_sessions import ChatSessions
from ..services.chat_services import process_chat

router = APIRouter(
    prefix="/chat",
    tags=["Chat"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency: TypeAlias = Annotated[Session, Depends(get_db)]

class ChatRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    session_id: UUID | None = None
    message: str = Field(..., min_length=1, description="Message cant be empty")

class ChatResponse(BaseModel):
    session_id : UUID
    response: str

@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest,  db: db_dependency):
    try:
        if request.session_id is None:
            sessions_model = ChatSessions(
                title = request.message[:100]
            )

            db.add(sessions_model)
            db.flush()
            db.refresh(sessions_model)

            active_session_id = sessions_model.session_id 
        else:
            active_session_id = request.session_id

        response = process_chat(request.message, active_session_id, db)

        if response is None:
            raise HTTPException(status_code=404, detail="Chat session not found")

        chat_messages_model = ChatMessages(
            session_id=active_session_id,
            role="user",
            content=request.message
        )

        chat_response_model = ChatMessages(
            session_id=active_session_id,
            role="assistant",
            content=response
        )

        db.add(chat_messages_model)
        db.add(chat_response_model)

        db.commit()

        return ChatResponse(
            session_id=active_session_id,
            response=response
        )

    except HTTPException as http_exc:
        db.rollback()
        raise http_exc
    
    except Exception as e:
        db.rollback()
        logging.error(f"Error pada chat: {e}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")