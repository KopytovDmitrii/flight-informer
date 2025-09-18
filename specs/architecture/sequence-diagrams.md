# Последовательности (в текстовом виде)

## 1. Пользователь отправляет сообщение о рейсах
1. UI → API Gateway: POST /api/v1/chats/{id}/messages
   - Параметры: `{ "text": "Какие рейсы завтра?", "airport_code": "DXB" }`
   - Валидация: обязательный выбор аэропорта из списка [DXB, LHR, CDG, SIN, HKG, AMS]

2. Chat Service:
   - Сохраняет сообщение в БД (таблица messages)
   - Публикует событие `chat.message.created` в RabbitMQ:
     ```json
     {
       "chat_id": "123",
       "message_id": "456",
       "text": "Какие рейсы завтра?",
       "airport_code": "DXB",
       "timestamp": "2023-10-15T12:00:00Z"
     }
     ```

3. LLM Service (подписан на `chat.message.created`):
   - Анализирует текст и извлекает даты/время
   - Формирует структурированный запрос к Schedule Service:
     ```json
     {
       "query_type": "get_flights",
       "airport": "DXB",
       "date": "2023-10-16",
       "limit": 10
     }
     ```
   - Отправляет запрос в Schedule Service (синхронный REST)

4. Schedule Service:
   - Проверяет кэш (Redis) по ключу `flights:DXB:2023-10-16`
   - Если нет в кэше → запрашивает данные у внешнего API аэропорта
   - Возвращает список рейсов

5. LLM Service:
   - Получает данные о рейсах
   - Форматирует ответ в удобочитаемый вид
   - Публикует событие `llm.answer.ready` в RabbitMQ:
     ```json
     {
       "chat_id": "123",
       "message_id": "456",
       "answer": "Завтра из DXB вылетают:\\n1. EK 123 в LHR в 08:00\\n2. EK 456 в SIN в 14:30..."
     }
     ```

6. Chat Service (подписан на `llm.answer.ready`):
   - Сохраняет ответ в БД
   - Отправляет уведомление в UI через WebSocket/SSE

7. UI:
   - Получает уведомление о новом сообщении
   - Запрашивает обновлённый чат: GET /api/v1/chats/123/messages
   - Отображает ответ ассистента

## 2. Кэширование данных
- Schedule Service кэширует ответы внешнего API на 15 минут
- Ключ кэша: `flights:{airport_code}:{date}`
- При запросе сначала проверяется кэш, затем внешний API
