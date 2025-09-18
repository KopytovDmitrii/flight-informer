from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from .routes import gateway, auth_proxy
import os

app = FastAPI(
    title="API Gateway",
    description="API Gateway for Flight Informer",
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

# Security
security = HTTPBearer()

# Include routers
app.include_router(gateway.router, prefix="/api/v1", tags=["gateway"])
app.include_router(auth_proxy.router, prefix="/auth", tags=["auth_proxy"])

@app.get("/")
async def root():
    return {"message": "API Gateway for Flight Informer"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}