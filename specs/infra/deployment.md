# Деплой

- Контейнеры: Docker, минимальные образы, non-root user.
- Оркестрация: Kubernetes (Helm Charts), HPA по CPU/RPS.
- БД: управляемый PostgreSQL, миграции через Job (Alembic).
- RabbitMQ: кластер/оператор, персистентные volume.
- Redis: кластер/сентинел.
- Канареечные релизы и откаты.
