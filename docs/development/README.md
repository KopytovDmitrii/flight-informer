# Development Documentation

This document provides guidance for developers working on the Flight Informer application.

## Prerequisites

- Python 3.11+
- Node.js 18+
- Docker and Docker Compose
- Git

## Project Structure

```
flight-informer/
├── backend/
│   ├── auth-service/
│   ├── chat-service/
│   ├── schedule-service/
│   ├── llm-service/
│   └── api-gateway/
├── frontend/
├── infra/
│   ├── docker/
│   └── k8s/
├── specs/
├── docs/
└── README.md
```

## Setting Up the Development Environment

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd flight-informer
   ```

2. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

3. Install dependencies:
   ```bash
   make setup
   ```

4. Start the services:
   ```bash
   make run
   ```

## Working with Services

Each backend service is a separate Python application with its own:
- `requirements.txt` - Python dependencies
- `requirements-dev.txt` - Development dependencies
- `Dockerfile` - Docker configuration
- `alembic.ini` - Database migration configuration
- `migrations/` - Database migration scripts
- `tests/` - Unit and integration tests

### Running a Service Locally

To run a service locally for development:

1. Navigate to the service directory:
   ```bash
   cd backend/auth-service
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   pip install -r requirements-dev.txt
   ```

3. Run the service:
   ```bash
   uvicorn app.main:app --reload
   ```

## Database Migrations

Database migrations are managed using Alembic. To create a new migration:

1. Navigate to the service directory:
   ```bash
   cd backend/auth-service
   ```

2. Create a new migration:
   ```bash
   alembic revision -m "Description of the migration"
   ```

3. Edit the generated migration file in `migrations/versions/`

4. Apply the migration:
   ```bash
   alembic upgrade head
   ```

## Testing

Tests are written using pytest. To run tests for a service:

1. Navigate to the service directory:
   ```bash
   cd backend/auth-service
   ```

2. Run tests:
   ```bash
   python -m pytest tests/ -v
   ```

## Frontend Development

The frontend is built with React and TypeScript. To start the development server:

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm run dev
   ```

## Code Style and Linting

### Backend
- Follow PEP 8 style guide
- Use type hints for all function signatures
- Use docstrings for all public functions and classes

### Frontend
- Follow Airbnb JavaScript style guide
- Use TypeScript for type safety
- Use ESLint for linting

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Write tests for your changes
5. Run all tests to ensure they pass
6. Commit your changes
7. Push to your fork
8. Create a pull request

## Debugging

### Backend Services
- Use the `--reload` flag with uvicorn for automatic reloading during development
- Check logs using `docker-compose logs <service-name>`
- Use the FastAPI interactive documentation at `http://localhost:<port>/docs`

### Frontend
- Check the browser console for errors
- Use React Developer Tools browser extension
- Enable Redux DevTools for state debugging

## Common Issues

### Database Connection Issues
- Ensure PostgreSQL is running
- Check database credentials in `.env`
- Verify network connectivity between services and database

### Authentication Issues
- Ensure Google OAuth2 credentials are correctly configured
- Check redirect URIs in Google Cloud Console
- Verify session cookie settings

### RabbitMQ Issues
- Ensure RabbitMQ is running
- Check connection credentials
- Verify exchange and queue declarations