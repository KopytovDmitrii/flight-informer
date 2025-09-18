# Топология RabbitMQ

## Exchanges
- chat.events (topic) — события чата и статусы обработки.
- llm.requests (direct) — запросы к LLM на обработку сообщений.
- llm.responses (direct) — ответы LLM, готовые к публикации в чат.

## Queues
- chat-service.inbox — подписка на llm.responses.
  - bind: llm.responses, routing: answer.ready
- llm-service.worker — подписка на llm.requests.
  - bind: llm.requests, routing: chat.message
- chat-service.events — подписка на chat.events (для внутренней оркестрации, опционально).
  - bind: chat.events, routing: chat.*

## Routing keys
- chat.message — новый пользовательский вопрос, требующий ответа LLM.
- answer.ready — готовый ответ LLM по сообщению чата.
- chat.* — сервисные события чата (создание, обновление статусов и т.п.).

## Политики
- DLX для ошибок, TTL для повторов, персистентность сообщений.
- Ограничение prefetch у воркеров LLM.
