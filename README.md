# Task Manager API

A simple backend project for managing users and tasks.

## Technologies
- Python
- FastAPI
- Uvicorn
- Docker

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Home |
| GET | /users | Get all users |
| POST | /users | Create a user |
| GET | /tasks | Get all tasks |
| POST | /tasks | Create a task |

## Run with Docker

Build the image:

docker build -t taskmanager .

Run the container:

docker run -p 8000:8000 taskmanager

Open:

http://localhost:8000/docs