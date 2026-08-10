from database import conn, cursor
from fastapi.responses import JSONResponse
from fastapi import FastAPI, HTTPException, Response, status, Header
from pydantic import BaseModel
import os
from dotenv import load_dotenv
from supabase import create_client, Client
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase: Client = create_client(
    SUPABASE_URL,
    SUPABASE_KEY
)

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

class SignUpRequest(BaseModel):
    email: str
    password: str


class LoginRequest(BaseModel):
    email: str
    password: str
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

@app.post("/auth/signup", status_code=201, summary="Sign up")
def signup(user: SignUpRequest):
    if not user.email.strip() or not user.password.strip():
        raise HTTPException(
            status_code=400,
            detail="Email and password are required"
    ) 
    try:
        response = supabase.auth.sign_up(
            {
                "email": user.email,
                "password": user.password,
            }
        )

        return {
            "user": response.user.model_dump()
        }
       
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
@app.post("/auth/login", summary="Log in")
def login(user: LoginRequest):

    if not user.email.strip() or not user.password.strip():
        raise HTTPException(
            status_code=400,
            detail="Email and password are required"
        )

    try:
        response = supabase.auth.sign_in_with_password(
            {
                "email": user.email,
                "password": user.password,
            }
        )

        return {
            "access_token": response.session.access_token,
            "refresh_token": response.session.refresh_token
        }

    except Exception:
        raise HTTPException(
            status_code=401,
            detail="Invalid login credentials"
        )
@app.get("/public/info", summary="Public information")
def public_info():
    return {
        "message": "Welcome stranger! This info is public."
    }
from fastapi import Request

@app.get("/protected/profile", summary="Protected profile")
def protected_profile(authorization: str = Header(None)):

    # Check if Authorization header exists
    if (
        authorization is None
        or not authorization.startswith("Bearer ")
        or authorization.split("Bearer ")[1].strip() == ""
    ):
        return JSONResponse(
            status_code=401,
            content={"error": "Access token required"}
        )

    token = authorization.split("Bearer ")[1]

    try:
        response = supabase.auth.get_user(token)

        return {
            "id": response.user.id,
            "email": response.user.email,
            "created_at": response.user.created_at
        }

    except Exception:
        return JSONResponse(
            status_code=401,
            content={"error": "Invalid or expired token"}
        )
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
    "INSERT INTO tasks (title, done) VALUES (%s, %s) RETURNING *",
    (task.title, False)
)

    new_task = cursor.fetchone()
    conn.commit()

    return new_task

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
        return JSONResponse(
    status_code=404,
    content={"error":"Task not found"}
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
        return JSONResponse(
    status_code=404,
    content={"error":"Task not found"}
)

    cursor.execute("DELETE FROM tasks WHERE id = %s", (task_id,))
    conn.commit()

    return Response(status_code=status.HTTP_204_NO_CONTENT)