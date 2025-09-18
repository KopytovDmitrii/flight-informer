from fastapi import APIRouter, HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import httpx
import os

router = APIRouter()
security = HTTPBearer()

# Service URLs
AUTH_SERVICE_URL = os.environ["AUTH_SERVICE_URL"]
CHAT_SERVICE_URL = os.environ["CHAT_SERVICE_URL"]

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """
    Get current user from auth service
    """
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(
                f"{AUTH_SERVICE_URL}/auth/v1/me",
                headers={"Authorization": f"Bearer {credentials.credentials}"}
            )
            if response.status_code == 200:
                return response.json()
            else:
                raise HTTPException(status_code=401, detail="Invalid credentials")
        except Exception as e:
            raise HTTPException(status_code=503, detail=f"Auth service unavailable: {str(e)}")

@router.get("/me")
async def get_current_user_profile(user: dict = Depends(get_current_user)):
    """
    Get current user
    """
    return user

@router.get("/chats")
async def list_chats(user: dict = Depends(get_current_user)):
    """
    Proxy to Chat list
    """
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(
                f"{CHAT_SERVICE_URL}/chat/v1/chats",
                params={"user_id": user["id"]}
            )
            return response.json()
        except Exception as e:
            raise HTTPException(status_code=503, detail=f"Chat service unavailable: {str(e)}")

@router.post("/chats")
async def create_chat(user: dict = Depends(get_current_user)):
    """
    Proxy create chat
    """
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(
                f"{CHAT_SERVICE_URL}/chat/v1/chats",
                json={"user_id": user["id"]}
            )
            return response.json()
        except Exception as e:
            raise HTTPException(status_code=503, detail=f"Chat service unavailable: {str(e)}")

@router.get("/chats/{chat_id}/messages")
async def get_messages(chat_id: str, user: dict = Depends(get_current_user)):
    """
    Proxy get messages
    """
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(
                f"{CHAT_SERVICE_URL}/chat/v1/chats/{chat_id}/messages"
            )
            return response.json()
        except Exception as e:
            raise HTTPException(status_code=503, detail=f"Chat service unavailable: {str(e)}")

@router.post("/chats/{chat_id}/messages")
async def send_message(chat_id: str, message: dict, user: dict = Depends(get_current_user)):
    """
    Proxy send message (publish to RabbitMQ)
    """
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(
                f"{CHAT_SERVICE_URL}/chat/v1/chats/{chat_id}/messages",
                json=message
            )
            return response.json()
        except Exception as e:
            raise HTTPException(status_code=503, detail=f"Chat service unavailable: {str(e)}")