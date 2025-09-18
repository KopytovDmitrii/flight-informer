# Состояние приложения

- auth: tokens, profile, status
- chats: items, status
- messages: byChatId, streamingStatus
- ui: currentChatId, airport, locale

API: RTK Query для `/api/v1` (gateway) + отдельные клиенты при необходимости.
Стриминг ответов: SSE/WebSocket канал подписки на ответы; фолбэк — polling.
