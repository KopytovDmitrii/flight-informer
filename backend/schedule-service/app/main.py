from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes import schedule
from .database import engine, Base
import asyncio

# Create tables
async def create_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app = FastAPI(
    title="Schedule Service",
    description="Schedule service for Flight Informer",
    version="1.0.0"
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
app.include_router(schedule.router, prefix="/schedule/v1", tags=["schedule"])

@app.on_event("startup")
async def startup_event():
    await create_tables()

@app.get("/")
async def root():
    return {"message": "Schedule Service for Flight Informer"}