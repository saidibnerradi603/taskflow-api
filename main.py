"""
TaskFlow API - A lightweight task management REST API
"""

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from datetime import datetime, timezone


app = FastAPI(
    title="TaskFlow API",
    description="A lightweight task management REST API",
    version="1.0.0",
)


# In-memory storage
tasks_db: dict[int, dict] = {}
task_counter = 0


# --- Schemas ---

class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    description: str = ""
    status: str = Field(default="pending", pattern="^(pending|in_progress|done)$")
    priority: str = Field(..., pattern="^(low|medium|high)$")


class TaskUpdate(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    description: str = ""
    status: str = Field(default="pending", pattern="^(pending|in_progress|done)$")


# --- Endpoints ---

@app.post("/todos", status_code=201)
async def create_task(task: TaskCreate):
    """Create a new todo"""
    global task_counter
    task_counter += 1
    new_task = {
        "id": task_counter,
        "title": task.title,
        "description": task.description,
        "status": task.status,
        "priority": task.priority,
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    tasks_db[task_counter] = new_task
    return new_task


@app.get("/tasks")
async def get_tasks(status: str | None = None):
    """Get all tasks, optionally filtered by status"""
    all_tasks = list(tasks_db.values())
    if status:
        all_tasks = [t for t in all_tasks if t["status"] == status]
    return all_tasks


@app.get("/tasks/find")
async def search_tasks(
    title: str | None = Query(None),
    status: str | None = Query(None),
):
    """Search tasks by title or status"""
    results = list(tasks_db.values())
    if title:
        results = [t for t in results if title.lower() in t["title"].lower()]
    if status:
        results = [t for t in results if t["status"] == status]
    return results


@app.get("/tasks/{task_id}")
async def get_task(task_id: int):
    """Get a specific task by ID"""
    if task_id not in tasks_db:
        raise HTTPException(status_code=404, detail="Task not found")
    return tasks_db[task_id]


@app.put("/tasks/{task_id}")
async def update_task(task_id: int, task: TaskUpdate):
    """Update a task"""
    if task_id not in tasks_db:
        raise HTTPException(status_code=404, detail="Task not found")
    tasks_db[task_id].update({
        "title": task.title,
        "description": task.description,
        "status": task.status,
    })
    return tasks_db[task_id]


@app.delete("/tasks/{task_id}")
async def delete_task(task_id: int):
    """Delete a task"""
    if task_id not in tasks_db:
        raise HTTPException(status_code=404, detail="Task not found")
    del tasks_db[task_id]
    return {"status": "removed"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
