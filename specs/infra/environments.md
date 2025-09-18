# Окружения

- dev: docker-compose, локальные сервисы.
- stage: близко к прод, ограниченные данные.
- prod: HA, автоскейлинг, бекапы БД, мониторинг.

Секреты: только через менеджер секретов (Vault/SSM), не в репозитории.

## OAuth redirect_uri
- dev:
  - FRONTEND_BASE_URL=http://localhost:5173
  - BACKEND_BASE_URL=http://localhost:8000
  - OAUTH_REDIRECT_URI=http://localhost:8000/auth/v1/callback
- stage:
  - FRONTEND_BASE_URL=https://stage.app.example.com
  - BACKEND_BASE_URL=https://stage.api.example.com
  - OAUTH_REDIRECT_URI=https://stage.api.example.com/auth/v1/callback
- prod:
  - FRONTEND_BASE_URL=https://app.example.com
  - BACKEND_BASE_URL=https://api.example.com
  - OAUTH_REDIRECT_URI=https://api.example.com/auth/v1/callback
