# Конфигурация backend

- DATABASE_URL, REDIS_URL, RABBITMQ_URL
- CACHE_TTL_MIN=10, SEARCH_TIMEOUT_MS=1500
- PROVIDERS=amadeus:enabled, skyscanner:enabled (пример)
- LOG_LEVEL=INFO, OTEL_EXPORTER_OTLP_ENDPOINT
- SECURITY (Google OAuth2/OIDC):
  - GOOGLE_CLIENT_ID
  - GOOGLE_CLIENT_SECRET
  - OAUTH_REDIRECT_URI (например, https://app.example.com/auth/callback)
  - ALLOWED_REDIRECT_URIS (через запятую для разных окружений)
  - SESSION_COOKIE_NAME, SESSION_COOKIE_SAMESITE, SESSION_COOKIE_SECURE=true
