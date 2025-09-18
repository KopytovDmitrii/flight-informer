# Требования к backend (Python/FastAPI)

- Фреймворк: FastAPI, Uvicorn/Gunicorn, Pydantic v2.
- Слои: API -> Service -> Repository -> Adapters.
- Валидация: Pydantic модели, строгая типизация.
- Кэш: Redis (TTL 5–15 мин) для кэша расписаний и ответов LLM при необходимости.
- БД: PostgreSQL, SQLAlchemy, Alembic миграции.
- Асинхронность: async/await, aio-pika для RabbitMQ.
- Конфигурация: pydantic-settings, 12-factor.
- Тесты: pytest, httpx, pytest-asyncio.

## Микросервисы
- auth-service: аутентификация (JWT), регистрация/логин/refresh.
- chat-service: чаты, сообщения, публикация событий `chat.message.created` в RabbitMQ.
- schedule-service: интеграция с FlightAPI.io, нормализация и кэширование.
- llm-service: интерпретация вопросов и генерация ответов, публикация `llm.answer.ready`.
- api-gateway: BFF, прокси к сервисам и публикация сообщений.

## Общие соглашения
- Логирование JSON, единые кореляционные идентификаторы (traceparent, requestId).
- Идемпотентность обработчиков сообщений (дедупликация по eventId).
- Версионирование контрактов API и событий (schemaVersion, /v1).
