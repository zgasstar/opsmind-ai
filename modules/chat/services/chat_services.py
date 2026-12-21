from .llm_services import generate_response
from .chat_prompt import SYSTEM_PROMPT
from core.database import SessionLocal
from ..models.models_chat_messages import ChatMessages
from ..models.models_chat_sessions import ChatSessions

def process_chat(message: str, active_session_id, db: SessionLocal) -> str:
    session = db.query(ChatSessions).filter(ChatSessions.session_id == active_session_id).first()

    if session is None:
        return None

    query = (
        db.query(ChatMessages)
        .filter(
            ChatMessages.session_id == active_session_id
        )
    )

    history = [
        {
            "role": chat_message.role,
            "content": chat_message.content
        }
        for chat_message in query.order_by(
            ChatMessages.created_at.asc()
        ).all()
    ]

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        *history,
        {
            "role": "user",
            "content": message
        }
    ]

    response = generate_response(messages)

    return response