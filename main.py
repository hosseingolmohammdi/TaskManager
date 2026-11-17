from fastapi import FastAPI

app = FastAPI(title="Task Manager")

users = []
tasks = []

@app.get("/")
def home():
    return {"message": "Task Manager is running"}

@app.get("/users")
def get_users():
    return users

@app.post("/users")
def create_user(name: str):
    user = {
        "id": len(users) + 1,
        "name": name
    }
    users.append(user)
    return user

@app.get("/tasks")
def get_tasks():
    return tasks

@app.post("/tasks")
def create_task(title: str):
    task = {
        "id": len(tasks) + 1,
        "title": title,
        "completed": False
    }
    tasks.append(task)
    return task