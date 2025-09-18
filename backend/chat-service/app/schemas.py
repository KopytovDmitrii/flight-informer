from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from enum import Enum

class AirportCode(str, Enum):
    DXB = "DXB"
    LHR = "LHR"
    CDG = "CDG"
    SIN = "SIN"
    HKG = "HKG"
    AMS = "AMS"

class MessageRole(str, Enum):
    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"

# Chat schemas
class ChatBase(BaseModel):
    airport: AirportCode

class ChatCreate(ChatBase):
    user_id: str

class Chat(ChatBase):
    id: str
    user_id: str
    created_at: datetime
    
    class Config:
        from_attributes = True

# Message schemas
class MessageBase(BaseModel):
    text: str
    role: MessageRole

class MessageCreate(MessageBase):
    pass

class Message(MessageBase):
    id: str
    chat_id: str
    created_at: datetime
    
    class Config:
        from_attributes = True

# Response schemas
class ChatListResponse(BaseModel):
    items: List[Chat]

class MessageListResponse(BaseModel):
    items: List[Message]

class SendMessageRequest(BaseModel):
    airport: AirportCode
    text: str