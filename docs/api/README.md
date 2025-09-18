# API Documentation

This directory contains the API documentation for all services in the Flight Informer application.

## Services

1. [Auth Service](auth.md) - Authentication and user management
2. [Chat Service](chat.md) - Chat functionality and message handling
3. [Schedule Service](schedule.md) - Flight schedule data and caching
4. [LLM Service](llm.md) - Language model processing and response generation
5. [API Gateway](gateway.md) - Entry point and request routing

## OpenAPI Specifications

Each service has its OpenAPI specification in the `specs/backend` directory:

- [Auth Service OpenAPI](../../specs/backend/auth/openapi.yaml)
- [Chat Service OpenAPI](../../specs/backend/chat/openapi.yaml)
- [Schedule Service OpenAPI](../../specs/backend/schedule/openapi.yaml)
- [LLM Service OpenAPI](../../specs/backend/llm/openapi.yaml)
- [API Gateway OpenAPI](../../specs/backend/gateway/openapi.yaml)

## Authentication

All API endpoints (except for authentication endpoints) require a valid JWT token in the Authorization header:

```
Authorization: Bearer <token>
```

## Rate Limiting

API endpoints are rate-limited to prevent abuse:
- 100 requests per minute for authenticated users
- 10 requests per minute for unauthenticated users

## Error Handling

All API responses follow a consistent error format:

```json
{
  "error": {
    "code": "error_code",
    "message": "Human-readable error message",
    "details": {
      "field": "error details"
    }
  }
}
```

## Versioning

API endpoints are versioned using the URL path:
- `/api/v1/` - Current stable version