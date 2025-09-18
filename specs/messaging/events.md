# События

## chat.message.created
Обязательные заголовки: traceparent, schemaVersion=1
```json
{
  "schemaVersion": 1,
  "eventId": "uuid",
  "occurredAt": "2025-01-01T10:00:00Z",
  "chatId": "uuid",
  "messageId": "uuid",
  "userId": "uuid",
  "airport": "SIN",
  "text": "Сколько рейсов прибыло из Германии?",
  "locale": "ru-RU"
}
```

## llm.answer.ready
Обязательные заголовки: traceparent, schemaVersion=1
```json
{
  "schemaVersion": 1,
  "eventId": "uuid",
  "occurredAt": "2025-01-01T10:00:02Z",
  "chatId": "uuid",
  "messageId": "uuid", 
  "replyToMessageId": "uuid",
  "answer": {
    "text": "За последние 24 часа из Германии прибыло 12 рейсов.",
    "sources": [
      {"type": "api", "provider": "FlightAPI.io", "endpoint": "/airport-schedule", "params": {"airport": "SIN"}}
    ]
  },
  "reasoning": {
    "intent": "count_arrivals_by_country",
    "constraints": {"airport": "SIN", "country": "DE"}
  }
}
```
