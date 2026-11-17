# API Contract - Task Manager

## Resources
- Users: مدیریت کاربران
- Tasks: مدیریت کارها

## API Endpoints

| Method | Endpoint | Description | Status Code |
|---|---|---|---|
| GET | / | صفحه اصلی | 200 |
| GET | /users | دریافت کاربران | 200 |
| POST | /users | ایجاد کاربر | 200 |
| GET | /tasks | دریافت کارها | 200 |
| POST | /tasks | ایجاد کار | 200 |

## Architecture Diagram

User
  |
  v
Internet
  |
  v
FastAPI Application
  |
  v
Users and Tasks

## Description
Users are used to manage users.
Tasks are used to manage tasks.
FastAPI receives requests and returns responses.