# Модель угроз (STRIDE)

- Spoofing: защита JWT/OAuth2, митигация — PKCE, короткие TTL.
- Tampering: подпись событий, HTTPS, целостность образов.
- Repudiation: аудит действий пользователей и админов.
- Information disclosure: шифрование в покое/полете, маскирование PII в логах.
- DoS: rate limit, защита очередей, квоты провайдеров.
- Elevation of privilege: RBAC, least privilege, секреты по ролям.
