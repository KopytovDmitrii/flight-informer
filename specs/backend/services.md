# Сервисы и интерфейсы

## Chat Service
- **create_chat**(userId: string, airport: string) → `{chat_id: string}`
  - Создаёт новый чат с привязкой к пользователю и выбранному аэропорту
  - Возвращает ID созданного чата

- **list_chats**(userId: string) → `List[Chat]`
  - Возвращает список чатов пользователя с метаданными (последнее сообщение, время)

- **get_chat_messages**(chatId: string, limit=50, offset=0) → `List[Message]`
  - Возвращает сообщения чата с пагинацией

- **send_message**(chatId: string, text: string, airport: string) → `{message_id: string}`
  - Валидирует аэропорт (должен быть из списка разрешённых)
  - Сохраняет сообщение в БД
  - Публикует событие `chat.message.created` в RabbitMQ
  - Возвращает ID созданного сообщения

## Schedule Service
- **get_flights**(airport: string, date: string, limit=10) → `List[Flight]`
  - Проверяет кэш (Redis) по ключу `flights:{airport}:{date}`
  - Если нет в кэше, запрашивает данные у внешнего API
  - Кэширует ответ на 15 минут
  - Возвращает список рейсов с основной информацией

- **get_flight_details**(flightId: string) → `FlightDetails`
  - Возвращает детальную информацию о рейсе

## LLM Service (подписан на `chat.message.created`)
- **process_message**(message: ChatMessage) → `void`
  - Анализирует текст сообщения, извлекает даты/время
  - Формирует структурированный запрос к Schedule Service
  - Получает данные о рейсах
  - Генерирует ответ с помощью LLM
  - Публикует событие `llm.answer.ready` с ответом

## Auth Service
- **get_user_profile**(userId: string) → `UserProfile`
  - Возвращает профиль пользователя (email, имя, аватар)

## Взаимодействие сервисов
1. Все асинхронные взаимодействия через RabbitMQ
2. Синхронные вызовы только между LLM Service и Schedule Service
3. Кэширование данных о рейсах на 15 минут
4. WebSocket для уведомлений UI о новых сообщениях

## Обработка ошибок
- Валидация входящих данных (400 Bad Request)
- Авторизация/аутентификация (401/403)
- Rate limiting (429 Too Many Requests)
- Внутренние ошибки (500) с request_id для логирования
