# Task Manager - Storage Architecture

## 1. Overview

This project uses FastAPI with PostgreSQL
and Redis to manage application data.

## 2. Main Data Storage

PostgreSQL is the primary database.

It stores:
- Users
- Tasks
- Task completion status

PostgreSQL provides persistent storage,
data consistency and relational database features.

## 3. Cache Storage

Redis is used as an in-memory cache.

It stores temporary copies of:
- Users list
- Tasks list

Cache expiration time is 60 seconds.

When users or tasks are modified,
the related cache is deleted.

## 4. Main Data vs Cache

| Feature | PostgreSQL | Redis |
|---|---|---|
| Purpose | Main storage | Cache |
| Data | Users and Tasks | Temporary copies |
| Persistence | Yes | Not required |
| Speed | Normal | Very fast |
| Expiration | No automatic TTL | 60 seconds |

## 5. Database Selection

### Why PostgreSQL?

- Supports relational data.
- Provides transactions.
- Ensures data consistency.
- Suitable for users and tasks.

### Why Redis?

- Provides fast data access.
- Reduces database queries.
- Suitable for temporary cached data.

### Why not MongoDB?

Task Manager has structured data
and clear relationships.

A relational database such as PostgreSQL
is a suitable choice for this project.

## 6. Storage Architecture

Client
  |
  v
FastAPI
  |
  +----> PostgreSQL (Main Data)
  |
  +----> Redis (Cache)

## 7. Conclusion

PostgreSQL stores the permanent application data,
while Redis improves performance by caching
frequently accessed information.

This architecture separates main data
from temporary cache data.