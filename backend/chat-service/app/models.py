from sqlalchemy import Column, String, DateTime, Enum, Text, ForeignKey
from sqlalchemy.sql import func
import uuid
from .database import Base
from enum import Enum as PyEnum

# Use String for ID when using SQLite, UUID for PostgreSQL
import os

if "sqlite" in os.getenv("DATABASE_URL", "").lower():
    IDType = String
    default_id = lambda: str(uuid.uuid4())
else:
    from sqlalchemy.dialects.postgresql import UUID
    def IDType(**kwargs): 
        return UUID(as_uuid=True, **kwargs)
    default_id = lambda: uuid.uuid4()

class AirportCode(str, PyEnum):
    DXB = "DXB"
    LHR = "LHR"
    CDG = "CDG"
    SIN = "SIN"
    HKG = "HKG"
    AMS = "AMS"

class Chat(Base):
    __tablename__ = "chats"
    
    id = Column(IDType(), primary_key=True, default=default_id)
    user_id = Column(IDType(), nullable=False)
    airport = Column(Enum(AirportCode), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    def __repr__(self):
        return f"<Chat(id='{self.id}', user_id='{self.user_id}', airport='{self.airport}')>"

class MessageRole(str, PyEnum):
    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"

class Message(Base):
    __tablename__ = "messages"
    
    id = Column(IDType(), primary_key=True, default=default_id)
    chat_id = Column(IDType(), ForeignKey("chats.id"), nullable=False)
    role = Column(Enum(MessageRole), nullable=False)
    text = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    def __repr__(self):
        return f"<Message(id='{self.id}', chat_id='{self.chat_id}', role='{self.role}')>"