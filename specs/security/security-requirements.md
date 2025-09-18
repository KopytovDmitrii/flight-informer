# Требования безопасности

- TLS 1.2+, HSTS, безопасные httpOnly/secure куки.
- Аутентификация: только Google OAuth2/OIDC (authorization_code + PKCE при необходимости).
- Нет паролей и локальной регистрации в системе.
- Хранение сессии: httpOnly Secure cookie (SameSite=Lax/Strict), access token в cookie/серверной сессии, не в localStorage.
- Защита потока: обязательные state и nonce; проверка iss/aud/exp у id_token.
- Ограничение redirect_uri на список доверенных доменов/окружений.
- Хранение секретов вне репозитория (Vault/SSM); ротация ключей.
- Регулярные обновления зависимостей, Dependabot/Renovate.
- Политики CORS — только необходимые источники.
- CSP для фронтенда, защита от XSS/CSRF.
