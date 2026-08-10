# Task API (FastAPI + PostgreSQL + Docker + Supabase Authentication)

A RESTful Task Management API built with **FastAPI**, **PostgreSQL**, **Docker**, and **Supabase Authentication**.

The API supports full CRUD operations for tasks, JWT-based user authentication, protected routes, logout functionality, and interactive API testing through Swagger UI.

---

## Features

- User Signup
- User Login
- JWT Authentication using Supabase
- Protected Profile Endpoint
- Protected Dashboard Endpoint
- User Logout
- Create Tasks
- View All Tasks
- View Task by ID
- Update Tasks
- Delete Tasks
- Health Check Endpoint
- PostgreSQL Database
- Docker Compose Support
- Persistent Database using Docker Volumes
- Swagger UI with Bearer Authentication

---

## Technologies Used

- Python
- FastAPI
- PostgreSQL
- Supabase Authentication
- Docker
- Docker Compose
- psycopg2
- Uvicorn
- python-dotenv

---

## Project Structure

```text
TaskAPI/
│
├── main.py
├── database.py
├── Dockerfile
├── compose.yaml
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── images/
│   ├── postgres_task.png
│   └── swagger.png
```

---

# Environment Variables

Create a `.env` file from the example.

### Linux / macOS

```bash
cp .env.example .env
```

### Windows Command Prompt

```cmd
copy .env.example .env
```

### Windows PowerShell

```powershell
Copy-Item .env.example .env
```

Your `.env` file should contain:

```env
DATABASE_URL=postgresql://postgres:dev@db:5432/tasks

SUPABASE_URL=your_supabase_project_url

SUPABASE_KEY=your_supabase_anon_key
```

> **Important:** Never commit your real `.env` file to GitHub.

---

# Installation

Clone the repository

```bash
git clone https://github.com/dlpallavi35-coder/TaskAPI.git
```

Move into the project

```bash
cd TaskAPI
```

Create your `.env` file from `.env.example`.

---

# Run the Project

Start the application and PostgreSQL using Docker.

```bash
docker compose up --build
```

This command starts

- PostgreSQL Database
- FastAPI Application

The API will be available at

```
http://127.0.0.1:8000
```

Swagger UI

```
http://127.0.0.1:8000/docs
```

---

# Authentication

## Step 1

Create a new account

```
POST /auth/signup
```

---

## Step 2

Login

```
POST /auth/login
```

Copy the returned **access_token**.

---

## Step 3

Open Swagger

```
http://127.0.0.1:8000/docs
```

Click the **Authorize** button.

Paste

```
Bearer <your_access_token>
```

Now you can access all protected endpoints.

---

# API Reference

| Method | Endpoint | Authentication | Description |
|---------|----------|---------------|-------------|
| POST | `/auth/signup` | No | Register a new user |
| POST | `/auth/login` | No | Login and receive JWT tokens |
| POST | `/auth/logout` | Yes | Logout current user |
| GET | `/public/info` | No | Public endpoint |
| GET | `/protected/profile` | Yes | View authenticated user's profile |
| GET | `/protected/dashboard` | Yes | Protected dashboard |
| GET | `/` | No | Root endpoint |
| GET | `/health` | No | Health check |
| GET | `/tasks` | No | Get all tasks |
| GET | `/tasks/{id}` | No | Get task by ID |
| POST | `/tasks` | No | Create task |
| PUT | `/tasks/{id}` | No | Update task |
| DELETE | `/tasks/{id}` | No | Delete task |

Unknown task IDs return **404 Not Found**.

---

# Example Request

Create a task

```bash
curl -X POST http://127.0.0.1:8000/tasks \
-H "Content-Type: application/json" \
-d "{\"title\":\"Learn Docker\"}"
```

Response

```http
HTTP/1.1 201 Created
```

---

# Database Persistence

The PostgreSQL database uses a Docker volume.

After creating tasks,

```bash
docker compose down
```

then

```bash
docker compose up
```

all previously created tasks remain available because the database volume is persistent.

---

# Screenshots

## PostgreSQL Database

```markdown
![Database](images/postgres_task.png)
```

---

## Swagger UI with Bearer Authentication

```markdown
![Swagger UI](images/swagger.png)
![Swagger UI](images/swagger2.png)
```

---

# Requirements

All Python dependencies are listed in

```
requirements.txt
```

Docker installs them automatically while building the application image.

---
