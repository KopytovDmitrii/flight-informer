# Требования к frontend (React)

- React 18, TypeScript, Vite.
- Состояние: Redux Toolkit или Zustand; RTK Query для API.
- Маршрутизация: React Router v6.
- UI: MUI/Ant Design.
- Формы: React Hook Form + Zod.
- i18n: react-i18next.
- Обработка времени: dayjs, хранить UTC, показывать локально.
- Аутентификация: только Google OAuth2/OIDC; вход через кнопку "Sign in with Google", редирект на `/auth/v1/login`.
- Без паролей/регистрации на сайте; профиль берется из `/auth/v1/me`, сессия — через httpOnly cookie.
