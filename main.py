from fastapi import FastAPI, HTTPException, status
from typing import List
from contextlib import asynccontextmanager
from models import TaskCreate, TaskUpdate, TaskResponse
from repository import TaskRepository, init_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(
    title="To-Do List CRUD API",
    description="Containerized FastAPI To-Do API connected to PostgreSQL via Docker Compose.",
    version="3.0.0",
    lifespan=lifespan
)

repo = TaskRepository()

@app.get("/", tags=["Metadata"])
def read_root():
    return {"message": "Welcome to the Containerized To-Do List API!"}

@app.get("/health", tags=["Metadata"])
def health_check():
    return {"status": "healthy"}

@app.get("/tasks", response_model=List[TaskResponse], tags=["Tasks"])
def get_all_tasks():
    return repo.get_all()

@app.get("/tasks/{task_id}", response_model=TaskResponse, tags=["Tasks"])
def get_task(task_id: int):
    task = repo.get_by_id(task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with ID {task_id} not found"
        )
    return task

@app.post("/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED, tags=["Tasks"])
def create_task(task: TaskCreate):
    if not task.title.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Title cannot be empty"
        )
    return repo.create(title=task.title)

@app.put("/tasks/{task_id}", response_model=TaskResponse, tags=["Tasks"])
def update_task(task_id: int, task: TaskUpdate):
    if task.title is not None and not task.title.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Title cannot be empty"
        )
    
    updated_task = repo.update(task_id=task_id, title=task.title, done=task.done)
    if not updated_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with ID {task_id} not found"
        )
    return updated_task

@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Tasks"])
def delete_task(task_id: int):
    success = repo.delete(task_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with ID {task_id} not found"
        )
    return None