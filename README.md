# Task Manager

A simple Task Manager REST API built with Python and FastAPI.

## Technologies

- Python 3.11
- FastAPI
- PostgreSQL
- Redis
- SQLAlchemy
- Docker

## Features

- Create and list users
- Create and list tasks
- Mark tasks as completed
- Persistent data storage with PostgreSQL
- Temporary caching with Redis
- Cache invalidation after data changes

## Storage Architecture

PostgreSQL is the primary database
for storing users and tasks.

Redis is used as a temporary cache
to improve response time and reduce
repeated database queries.

For more information, see:

STORAGE_ARCHITECTURE.md

## Run with Docker Compose

```bash
docker compose up --build
```

API address:

http://localhost:8000

API documentation:

http://localhost:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | API status |
| GET | /users | List users |
| POST | /users?name=Ali | Create user |
| GET | /tasks | List tasks |
| POST | /tasks?title=Study | Create task |
| PATCH | /tasks/1/complete | Complete task |

## Author

Hossein Golmohammadi
