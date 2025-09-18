# Flight Informer Backend Services

This directory contains all the backend microservices for the Flight Informer application.

## Services

1. **API Gateway** - Routes requests to appropriate services and acts as a BFF (Backend for Frontend)
2. **Auth Service** - Handles user authentication via Google OAuth2
3. **Chat Service** - Manages chat sessions and messages
4. **Schedule Service** - Fetches and caches flight data
5. **LLM Service** - Processes user questions using language models

## Starting Services

### Using PowerShell Script (Recommended)

Run the PowerShell script to start all services in separate windows:

```powershell
.\start-services.ps1
```

### Using Batch Script

Alternatively, you can use the batch script:

```cmd
start-services.bat
```

## Service Ports

- API Gateway: http://localhost:8000
- Auth Service: http://localhost:8001
- Chat Service: http://localhost:8002
- Schedule Service: http://localhost:8003
- LLM Service: http://localhost:8004

## Development Configuration

All services are configured to use in-memory SQLite databases for testing purposes, so no external database setup is required.

Redis and RabbitMQ dependencies have been disabled for simplified local development.