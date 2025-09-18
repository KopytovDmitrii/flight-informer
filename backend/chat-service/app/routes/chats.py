from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..database import get_db
from ..models import Chat
from ..schemas import ChatCreate, Chat, ChatListResponse
import uuid

router = APIRouter()

@router.get("/chats", response_model=ChatListResponse)
async def list_chats(user_id: str, db: AsyncSession = Depends(get_db)):
    """
    List user chats
    """
    result = await db.execute(select(Chat).where(Chat.user_id == user_id))
    chats = result.scalars().all()
    return ChatListResponse(items=[Chat.from_orm(chat) for chat in chats])

@router.post("/chats", status_code=status.HTTP_201_CREATED)
async def create_chat(chat: ChatCreate, db: AsyncSession = Depends(get_db)):
    """
    Create chat
    """
    db_chat = Chat(
        user_id=chat.user_id,
        airport=chat.airport
    )
    db.add(db_chat)
    await db.commit()
    await db.refresh(db_chat)
    return {"chat_id": str(db_chat.id)}