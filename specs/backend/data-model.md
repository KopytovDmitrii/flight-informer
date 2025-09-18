# Модель данных (PostgreSQL)

- users (id, email, locale, created_at)
- chats (id, user_id, airport, created_at)
- messages (id, chat_id, role, text, created_at)
- schedule_cache (airport, fetched_at, payload_json, ttl_until)

Индексы: chats.user_id, messages.chat_id + created_at; schedule_cache.airport, schedule_cache.fetched_at DESC.
