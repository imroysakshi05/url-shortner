# URL Shortener

A full-stack URL shortener built with **FastAPI**, **PostgreSQL**, and **Redis** on the backend, and **React (Vite)** on the frontend. It supports user accounts with JWT authentication, per-user URL management, click tracking, Redis caching for fast redirects, and an admin dashboard.

## Features

- 🔗 **Shorten URLs** — generate short codes for long URLs
- 👤 **Authentication** — sign up and log in with JWT-based auth (OAuth2 password flow)
- 📊 **Click tracking** — every redirect increments a click counter
- ⚡ **Redis caching** — redirects are served from cache to reduce database load
- 🗂 **Per-user management** — list, update, and delete your own URLs
- 🛡 **Admin dashboard** — admins can view all users and URLs and global stats
- 🌐 **React frontend** — login, dashboard, per-URL stats, and admin views

## Tech Stack

| Layer     | Technology                                        |
| --------- | ------------------------------------------------- |
| Backend   | FastAPI, SQLAlchemy 2.0, Pydantic v2, Uvicorn     |
| Database  | PostgreSQL 16 (via `psycopg` 3)                   |
| Cache     | Redis 7                                           |
| Auth      | `python-jose` (JWT), `passlib` + `bcrypt`         |
| Migrations| Alembic                                           |
| Frontend  | React 19, Vite, React Router, Axios               |

## Project Structure

```
url-shortner/
├── app/
│   ├── main.py               # FastAPI app, CORS, middleware, route registration
│   ├── core/
│   │   ├── config.py         # Settings loaded from .env (pydantic-settings)
│   │   ├── dependencies.py   # get_current_user, require_admin, get_app_info
│   │   └── middleware.py     # Request timing logger
│   ├── db/
│   │   ├── session.py        # SQLAlchemy engine + get_db session
│   │   ├── redis.py          # Redis client
│   │   ├── base.py / base_class.py
│   │   └── dependencies.py
│   ├── models/               # SQLAlchemy models (URL, User)
│   ├── schemas/              # Pydantic request/response schemas
│   ├── crud/                 # DB access functions (url, user)
│   ├── services/             # Business logic (url_service, auth, shortener)
│   └── routers/              # API routes (url, auth, admin)
├── alembic/                  # Database migrations
├── frontend/                 # React + Vite single-page app
├── docker-compose.yml        # PostgreSQL + Redis services
├── requirements.txt
└── alembic.ini
```

## Prerequisites

- Python 3.11+
- Node.js 18+ (for the frontend)
- Docker & Docker Compose (for PostgreSQL and Redis)

## Getting Started

### 1. Start PostgreSQL and Redis

```bash
docker compose up -d
```

This starts:
- PostgreSQL on `localhost:5432` (db `url_shortener`, user/password `postgres`/`postgres`)
- Redis on `localhost:6379`

### 2. Configure environment variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/url_shortener
REDIS_URL=redis://localhost:6379
SECRET_KEY=change-me-to-a-long-random-string
```

Optional settings (defaults shown in `app/core/config.py`):

```env
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
APP_NAME=URL Shortener
VERSION=1.0.0
```

### 3. Set up the backend

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 4. Run database migrations

```bash
alembic upgrade head
```

### 5. Start the backend server

```bash
uvicorn app.main:app --reload
```

The API runs at `http://localhost:8000`. Interactive docs are available at `http://localhost:8000/docs`.

### 6. Start the frontend

```bash
cd frontend
npm install
npm run dev
```

The frontend runs at `http://localhost:5173` and talks to the backend at `http://127.0.0.1:8000`.

## API Reference

### System

| Method | Path         | Description                          |
| ------ | ------------ | ------------------------------------ |
| GET    | `/health`    | Health check                         |
| GET    | `/db-check`  | Verifies the database connection     |
| GET    | `/info`      | App name and version                 |
| GET    | `/me`        | Current authenticated user (auth)    |

### Auth

| Method | Path            | Description                                       |
| ------ | --------------- | ------------------------------------------------- |
| POST   | `/auth/signup`  | Register a new user (`email`, `password`)         |
| POST   | `/auth/login`   | Log in; returns a JWT bearer token (OAuth2 form)  |

### URLs (require authentication unless noted)

| Method | Path                   | Description                                   |
| ------ | ---------------------- | --------------------------------------------- |
| POST   | `/shorten`             | Create a short URL for `original_url`         |
| GET    | `/my-urls`             | List URLs owned by the current user           |
| PUT    | `/{short_code}`        | Update the destination of an owned URL        |
| DELETE | `/{short_code}`        | Delete an owned URL                           |
| GET    | `/{short_code}`        | **Public** — redirect to the original URL     |
| GET    | `/stats/{short_code}`  | **Public** — click count and metadata         |

### Admin (require an `admin` role)

| Method | Path            | Description                        |
| ------ | --------------- | ---------------------------------- |
| GET    | `/admin/stats`  | Total user and URL counts          |
| GET    | `/admin/urls`   | List all URLs across all users     |

## How It Works

- **Short codes** are 6-character random alphanumeric strings ([app/services/shortener.py](app/services/shortener.py)), regenerated on collision.
- **Redirects** first check Redis (`url:{short_code}`); on a miss the URL is loaded from Postgres and cached for 1 hour. Every redirect increments the click counter ([app/services/url_service.py](app/services/url_service.py)).
- **Auth** uses OAuth2 password flow. Passwords are hashed with bcrypt and tokens are signed JWTs whose `sub` claim holds the user email ([app/services/auth.py](app/services/auth.py)).
- **Authorization** — update/delete operations verify the URL's `owner_id` matches the current user; admin routes require `role == "admin"` ([app/core/dependencies.py](app/core/dependencies.py)).
- Cache entries are updated on URL edits and removed on deletes to keep redirects consistent.

## Notes

- The `admin` role is not assigned through the API; promote a user by updating their `role` column to `"admin"` directly in the database.
- The shortened URL base host is currently hardcoded to `http://localhost:8000` in [app/routers/url.py](app/routers/url.py).
- `test_redis.py` is a small standalone script for verifying Redis connectivity.
