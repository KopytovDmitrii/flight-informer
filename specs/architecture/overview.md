# Обзор архитектуры

- Назначение: ответы на вопросы пользователей о рейсах для одного из 6 аэропортов (DXB, LHR, CDG, SIN, HKG, AMS) на основе данных Airport Schedule API от FlightAPI.io и интерпретации LLM.
- Стек: Backend — Python (FastAPI, отдельные микросервисы), Frontend — React, брокер — RabbitMQ, хранилище — PostgreSQL, кеш — Redis.
- Стиль: микросервисная архитектура с четкими доменными границами.
- Интеграции: внешний поставщик данных FlightAPI.io (Airport Schedule API) через сервис `schedule-service`.
- Коммуникации:
  - Синхронно: REST API (JSON) от фронта к `api-gateway`.
  - Асинхронно: события в RabbitMQ между сервисами (чатовые события, запросы/ответы LLM, инжест расписаний).
- Хранилище: пользователи, чаты, сообщения, кэшированные расписания рейсов по аэропорту.
- Наблюдаемость: логирование (JSON), метрики (Prometheus), трассировки (OpenTelemetry).

## Контексты
- Пользователь: выбирает аэропорт, задает вопрос, получает ответ.
- Админ/интегратор: управляет ключами FlightAPI, лимитами и обновлениями кэша расписаний.

## Сервисы
- api-gateway (FastAPI): публичный REST, маршрутизация и BFF-слой для фронтенда.
- auth-service (FastAPI): регистрация/логин, управление сессией/JWT.
- chat-service (FastAPI): чаты, сообщения, история, валидация вопросов (1 аэропорт за раз).
- schedule-service (FastAPI): прокси/кэш к FlightAPI.io (расписания, направления, страны прибытия).
- llm-service (FastAPI/worker): интерпретация вопроса и генерация ответа на основе данных от schedule-service.

## Потоки данных (упрощенно)
1) React → api-gateway → chat-service: создание сообщения вопроса.
2) chat-service → RabbitMQ: событие chat.message.created.
3) llm-service ← RabbitMQ: обрабатывает вопрос, запрашивает данные у schedule-service (REST) с кэшированием.
4) llm-service → RabbitMQ: событие llm.answer.ready.
5) chat-service ← RabbitMQ: сохраняет ответ, уведомляет клиента через polling/SSE/WebSocket (выбор будет определен на этапе реализации).
