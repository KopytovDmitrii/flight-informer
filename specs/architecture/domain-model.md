# Доменная модель (упрощенно)

- User: id, email, locale.
- Chat: id, userId, airport, createdAt.
- Message: id, chatId, role(user|assistant|system), text, createdAt.
- Airport: code ∈ {DXB, LHR, CDG, SIN, HKG, AMS}.
- ScheduleSnapshot: airport, fetchedAt, data (нормализованные агрегаты для быстрых ответов), ttl.
