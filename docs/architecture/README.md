# Architecture Documentation

This document provides an overview of the Flight Informer application architecture.

## Overview

Flight Informer is a microservices-based application that allows users to ask questions about flight schedules for specific airports and receive AI-powered responses.

## High-Level Architecture

```
┌─────────────────┐    ┌──────────────────┐
│   Frontend      │    │   API Gateway    │
│   (React)       │◄──►│   (FastAPI)      │
└─────────────────┘    └──────────────────┘
                                │
        ┌───────────────────────┼───────────────────────┐
        ▼                       ▼                       ▼
┌───────────────┐      ┌─────────────────┐     ┌────────────────┐
│  Auth Service │      │  Chat Service   │     │ Schedule Service│
│  (FastAPI)    │      │  (FastAPI)      │     │  (FastAPI)     │
└───────────────┘      └─────────────────┘     └────────────────┘
        ▲                       ▲                       ▲
        │                       │                       │
        ▼                       ▼                       ▼
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   PostgreSQL    │    │   RabbitMQ       │    │     Redis       │
└─────────────────┘    └──────────────────┘    └─────────────────┘
                                ▲
                                │
                        ┌───────┴────────┐
                        ▼                ▼
                ┌──────────────┐  ┌──────────────┐
                │ LLM Service  │  │  LLM Service │
                │ (FastAPI)    │  │  Workers     │
                └──────────────┘  └──────────────┘
```

## Services

### Frontend
- Built with React and TypeScript
- Communicates with the API Gateway
- Provides user interface for chat functionality

### API Gateway
- Entry point for all client requests
- Routes requests to appropriate services
- Handles authentication and authorization

### Auth Service
- Manages user authentication via Google OAuth2
- Issues and validates JWT tokens
- Stores user profiles

### Chat Service
- Manages chat sessions and message history
- Handles message creation and retrieval
- Publishes chat events to RabbitMQ

### Schedule Service
- Integrates with FlightAPI.io for flight data
- Caches flight schedule data in Redis
- Provides flight information endpoints

### LLM Service
- Processes user questions using language models
- Generates responses based on flight data
- Consumes messages from RabbitMQ

## Data Flow

1. User authenticates via Google OAuth2 through the Auth Service
2. User creates a chat session with a selected airport
3. User sends a message/question in the chat
4. Chat Service saves the message and publishes an event to RabbitMQ
5. LLM Service consumes the event and processes the question
6. LLM Service calls Schedule Service to get relevant flight data
7. LLM Service generates a response using an LLM
8. LLM Service publishes the response to RabbitMQ
9. Chat Service consumes the response and saves it
10. Frontend receives the response via polling or WebSocket

## Infrastructure

### Database
- PostgreSQL for persistent data storage
- Separate databases for each service

### Caching
- Redis for caching flight schedule data
- TTL-based expiration for cached data

### Messaging
- RabbitMQ for asynchronous communication between services
- Topic-based exchanges for event routing

### Deployment
- Docker containers for each service
- Docker Compose for local development
- Kubernetes for production deployment