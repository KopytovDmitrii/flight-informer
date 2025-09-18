from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes import llm
from .services import message_processor
import asyncio

app = FastAPI(
    title="LLM Service",
    description="LLM service for Flight Informer",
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
app.include_router(llm.router, prefix="/llm/v1", tags=["llm"])

@app.on_event("startup")
async def startup_event():
    # Start message processor
    asyncio.create_task(message_processor.start_consuming())

@app.get("/")
async def root():
    return {"message": "LLM Service for Flight Informer"}