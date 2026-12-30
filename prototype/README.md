# Module 17 Prototype

This is an exploratory training scaffold. The native Jira dashboard remains the
intended user-facing product; this scaffold does not replace it or implement
product functionality.

## Frontend

The frontend uses React 18, Vite, and React Router DOM 7. Routing is kept in
`frontend/src/routes/AppRoutes.jsx` and currently defines only the neutral `/`
training route.

```powershell
cd frontend
npm.cmd run dev
npm.cmd run build
npm.cmd test
```

## Backend

The backend uses Node.js and Express. It starts locally on `127.0.0.1:3000`
unless `PORT` is set. Its `/api` route boundary is intentionally empty.

```powershell
cd backend
npm.cmd start
npm.cmd test
```

## Scope and services

The Compose file contains frontend/backend placeholders only. PostgreSQL 15 is
an unused placeholder with an unresolved role; no database service or
persistence is configured. There are no live Jira/Confluence integrations,
product endpoints, credentials, or frontend/backend API calls.
