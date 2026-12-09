from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from models import User, Task
from cache import get_cache, set_cache, delete_cache


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Task Manager API",
    description="Task Manager with PostgreSQL and Redis",
    version="2.0.0",
    lifespan=lifespan
)


@app.get("/")
def home():
    return {
        "message": "Task Manager is running",
        "database": "PostgreSQL",
        "cache": "Redis"
    }


@app.get("/users")
def get_users(db: Session = Depends(get_db)):
    cached = get_cache("users")

    if cached is not None:
        return cached

    users = db.query(User).order_by(User.id).all()

    result = [
        {"id": user.id, "name": user.name}
        for user in users
    ]

    set_cache("users", result)
    return result


@app.post("/users")
def create_user(name: str, db: Session = Depends(get_db)):
    user = User(name=name)

    db.add(user)
    db.commit()
    db.refresh(user)

    delete_cache("users")

    return {"id": user.id, "name": user.name}


@app.get("/tasks")
def get_tasks(db: Session = Depends(get_db)):
    cached = get_cache("tasks")

    if cached is not None:
        return cached

    tasks = db.query(Task).order_by(Task.id).all()

    result = [
        {
            "id": task.id,
            "title": task.title,
            "completed": task.completed
        }
        for task in tasks
    ]

    set_cache("tasks", result)
    return result


@app.post("/tasks")
def create_task(title: str, db: Session = Depends(get_db)):
    task = Task(title=title, completed=False)

    db.add(task)
    db.commit()
    db.refresh(task)

    delete_cache("tasks")

    return {
        "id": task.id,
        "title": task.title,
        "completed": task.completed
    }


@app.patch("/tasks/{task_id}/complete")
def complete_task(
    task_id: int,
    db: Session = Depends(get_db)
):
    task = db.query(Task).filter(Task.id == task_id).first()

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    task.completed = True
    db.commit()
    db.refresh(task)

    delete_cache("tasks")

    return {
        "id": task.id,
        "title": task.title,
        "completed": task.completed
    }
