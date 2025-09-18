from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import RedirectResponse
from sqlalchemy.ext.asyncio import AsyncSession
from authlib.integrations.starlette_client import OAuth
from starlette.requests import Request
from starlette.config import Config
import jwt
from datetime import datetime, timedelta

from ..database import get_db
from ..models import User
from ..schemas import User as UserSchema, UserCreate
from ..config import settings

router = APIRouter()

# OAuth settings
config = Config(environ={'SECRET_KEY': settings.session_secret_key})
oauth = OAuth(config)
oauth.register(
    name='google',
    server_metadata_url='https://accounts.google.com/.well-known/openid-configuration',
    client_id=settings.google_client_id,
    client_secret=settings.google_client_secret,
    client_kwargs={
        'scope': 'openid email profile'
    }
)

@router.get("/login")
async def login(request: Request):
    redirect_uri = settings.oauth_redirect_uri
    return await oauth.google.authorize_redirect(request, redirect_uri)

@router.get("/callback")
async def oauth_callback(request: Request, db: AsyncSession = Depends(get_db)):
    token = await oauth.google.authorize_access_token(request)
    user_info = token.get('userinfo')

    if not user_info:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Could not fetch user info")

    email = user_info.get('email')
    if not email:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email not found in user info")

    result = await db.execute(User.__table__.select().where(User.email == email))
    user = result.fetchone()

    if not user:
        user_data = UserCreate(
            email=email,
            name=user_info.get('name'),
            picture=user_info.get('picture')
        )
        db_user = User(**user_data.dict())
        db.add(db_user)
        await db.commit()
        await db.refresh(db_user)
        user = db_user

    # Create JWT token
    to_encode = {
        "sub": user.email,
        "exp": datetime.utcnow() + timedelta(minutes=settings.access_token_expire_minutes)
    }
    encoded_jwt = jwt.encode(to_encode, settings.secret_key, algorithm=settings.algorithm)

    frontend_redirect_url = settings.allowed_redirect_uris.split(',')[0].strip()
    response = RedirectResponse(url=frontend_redirect_url)
    response.set_cookie(
        key=settings.session_cookie_name,
        value=encoded_jwt,
        httponly=True,
        samesite=settings.session_cookie_samesite,
        secure=settings.session_cookie_secure
    )
    return response

@router.post("/logout")
async def logout():
    response = RedirectResponse(url="/")
    response.delete_cookie(key=settings.session_cookie_name)
    return response

@router.get("/me", response_model=UserSchema)
async def get_current_user(request: Request, db: AsyncSession = Depends(get_db)):
    token = request.cookies.get(settings.session_cookie_name)
    if not token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authenticated")

    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])
        email: str = payload.get("sub")
        if email is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    except jwt.PyJWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")

    result = await db.execute(User.__table__.select().where(User.email == email))
    user = result.fetchone()

    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    return user
