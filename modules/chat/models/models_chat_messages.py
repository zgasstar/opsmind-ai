from sqlalchemy import Column, Integer, String, Text, Boolean, TIMESTAMP, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID, ENUM
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from core.database import Base
from datetime import datetime, timezone
import uuid

class ChatMessages(Base):
    __tablename__ = "chat_messages"
    __table_args__ = {"schema": "chat"}

    message_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    session_id = Column(UUID(as_uuid=True), ForeignKey("chat.chat_sessions.session_id",ondelete="CASCADE"),nullable=False, index=True)
    role = Column(String(50), nullable=False)
    content = Column(Text, nullable=False)

    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now(), nullable=False)

    chatsessions = relationship("ChatSessions", back_populates="chatmessages")