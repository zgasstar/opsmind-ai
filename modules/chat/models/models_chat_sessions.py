from sqlalchemy import Column, Integer, String, Text, Boolean, TIMESTAMP, DateTime
from sqlalchemy.dialects.postgresql import UUID, ENUM
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from core.database import Base
from datetime import datetime, timezone
import uuid

class ChatSessions(Base):
    __tablename__ = "chat_sessions"
    __table_args__ = {"schema": "chat"}

    session_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    user_id = Column(UUID(as_uuid=True), nullable=True)
    title = Column(String(255), nullable=True)

    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(TIMESTAMP(timezone=True), nullable=True)

    chatmessages = relationship("ChatMessages", back_populates="chatsessions")