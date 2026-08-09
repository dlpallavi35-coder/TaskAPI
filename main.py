from database import conn, cursor
from fastapi.responses import JSONResponse
from fastapi import FastAPI, HTTPException, Response, status
from pydantic import BaseModel

app = FastAPI(
    title="Task API",
    description="A simple Task Management API built with FastAPI.",
    version="1.0"
)



# -----------------------------
# Request Models
# -----------------------------

# Used when creating a task
class TaskCreate(BaseModel):
    title: str


# Used when updating a task
class TaskUpdate(BaseModel):
    title: str
    done: bool


# -----------------------------
# Root Endpoint
# -----------------------------
@app.get("/", summary="Root")
def root():
    return {
        "name": "Task API",
        "version": "1.0",
        "endpoints": [
            "/health",
            "/tasks"
        ]
    }


# -----------------------------
# Health Check
# -----------------------------
@app.get("/health", summary="Health Check")
def health():
    return {
        "status": "ok"
    }


# -----------------------------
# Get All Tasks
# -----------------------------
@app.get("/tasks")
def get_tasks():
    cursor.execute("SELECT * FROM tasks")
    rows = cursor.fetchall()

    tasks = []
    for row in rows:
        tasks.append({
            "id": row["id"],
            "title": row["title"],
            "done": bool(row["done"])
        })

    return tasks

# -----------------------------
# Get One Task
# -----------------------------
@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    cursor.execute("SELECT * FROM tasks WHERE id = %s", (task_id,))
    row = cursor.fetchone()

    if row is None:
        return JSONResponse(
        status_code=404,
        content={"error": "Task not found"}
    )

    return {
        "id": row["id"],
        "title": row["title"],
        "done": bool(row["done"])
    }
    


# -----------------------------
# Create Task
# -----------------------------
@app.post("/tasks", status_code=201)
def create_task(task: TaskCreate):

    if not task.title.strip():
        raise HTTPException(status_code=400, detail="Title is required")

    cursor.execute(
    "INSERT INTO tasks (title, done) VALUES (%s, %s) RETURNING id",
    (task.title, False)
)
    conn.commit()

    task_id = cursor.fetchone()["id"]
    conn.commit()

    return {
        "id": task_id,
        "title": task.title,
        "done": False
    }

# -----------------------------
# Update Task
# -----------------------------
@app.put("/tasks/{task_id}", summary="Update a task")
def update_task(task_id: int, updated_task: TaskUpdate):

    if updated_task.title.strip() == "":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Title cannot be empty"
        )

    cursor.execute("SELECT * FROM tasks WHERE id = %s", (task_id,))
    row = cursor.fetchone()

    if row is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    cursor.execute(
    "UPDATE tasks SET title = %s, done = %s WHERE id = %s",
    (updated_task.title, updated_task.done, task_id)
)
    conn.commit()

    return {
        "id": task_id,
        "title": updated_task.title,
        "done": updated_task.done
    }


# -----------------------------
# Delete Task
# -----------------------------
@app.delete(
    "/tasks/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a task"
)
def delete_task(task_id: int):

    cursor.execute("SELECT * FROM tasks WHERE id = %s", (task_id,))
    row = cursor.fetchone()

    if row is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    cursor.execute("DELETE FROM tasks WHERE id = %s", (task_id,))
    conn.commit()

    return Response(status_code=status.HTTP_204_NO_CONTENT)