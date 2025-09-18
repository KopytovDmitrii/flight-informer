from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.sessions import SessionMiddleware
from .routes import auth
from .database import engine, Base
from sqlalchemy.ext.asyncio import AsyncEngine
from .config import settings
import asyncio

# Create tables
async def create_tables():
    if isinstance(engine, AsyncEngine):
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
    else:
        # Synchronous engine
        with engine.begin() as conn:
            Base.metadata.create_all(engine)

app = FastAPI(
    title="Auth Service",
    description="Authentication service for Flight Informer",
    version="1.0.0"
)

# Add Session middleware
app.add_middleware(
    SessionMiddleware,
    secret_key=settings.session_secret_key,
    session_cookie=settings.session_cookie_name,
    https_only=settings.session_cookie_secure,
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, tags=["auth"])

@app.on_event("startup")
async def startup_event():
    await create_tables()

@app.get("/")
async def root():
    return {"message": "Auth Service for Flight Informer"}
