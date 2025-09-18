from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..database import get_db
from ..models import Message, Chat
from ..schemas import MessageCreate, Message, MessageListResponse, SendMessageRequest
import uuid
import aio_pika
import os

router = APIRouter()

@router.get("/chats/{chat_id}/messages", response_model=MessageListResponse)
async def list_messages(chat_id: str, db: AsyncSession = Depends(get_db)):
    """
    List messages
    """
    result = await db.execute(select(Message).where(Message.chat_id == chat_id))
    messages = result.scalars().all()
    return MessageListResponse(items=[Message.from_orm(msg) for msg in messages])

@router.post("/chats/{chat_id}/messages", status_code=status.HTTP_202_ACCEPTED)
async def send_message(chat_id: str, message: SendMessageRequest, db: AsyncSession = Depends(get_db)):
    """
    Send message
    """
    # Validate chat exists
    result = await db.execute(select(Chat).where(Chat.id == chat_id))
    db_chat = result.scalar_one_or_none()
    if not db_chat:
        raise HTTPException(status_code=404, detail="Chat not found")
    
    # Validate airport matches chat
    if message.airport != db_chat.airport:
        raise HTTPException(status_code=400, detail="Airport must match chat airport")
    
    # Create user message
    db_message = Message(
        chat_id=chat_id,
        role="user",
        text=message.text
    )
    db.add(db_message)
    await db.commit()
    await db.refresh(db_message)
    
    # Publish event to RabbitMQ
    try:
        rabbitmq_url = os.getenv("RABBITMQ_URL", "amqp://user:password@localhost:5672/")
        connection = await aio_pika.connect_robust(rabbitmq_url)
        channel = await connection.channel()
        
        # Declare exchange
        exchange = await channel.declare_exchange('chat.events', aio_pika.ExchangeType.TOPIC)
        
        # Create message body
        message_body = {
            "schemaVersion": 1,
            "eventId": str(uuid.uuid4()),
            "occurredAt": db_message.created_at.isoformat() + "Z",
            "chatId": str(chat_id),
            "messageId": str(db_message.id),
            "userId": str(db_chat.user_id),
            "airport": message.airport,
            "text": message.text,
            "locale": "ru-RU"
        }
        
        # Publish message
        await exchange.publish(
            aio_pika.Message(
                body=str(message_body).encode(),
                headers={
                    "traceparent": str(uuid.uuid4()),
                    "schemaVersion": "1"
                }
            ),
            routing_key="chat.message"
        )
        
        await connection.close()
    except Exception as e:
        # Log error but don't fail the request
        print(f"Failed to publish message to RabbitMQ: {e}")
    
    return {"message_id": str(db_message.id)}