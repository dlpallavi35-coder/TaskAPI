# Task API (FastAPI + PostgreSQL + Docker)

A REST API built with **FastAPI** and **PostgreSQL** that supports full CRUD (Create, Read, Update, Delete) operations for managing tasks.

The application is containerized using **Docker Compose**, allowing both the API and PostgreSQL database to start with a single command.

---

## Features

- Create tasks
- View all tasks
- View a task by ID
- Update tasks
- Delete tasks
- Health check endpoint
- PostgreSQL database
- Docker Compose support
- Persistent database using Docker volumes

---

## Technologies Used

- Python
- FastAPI
- PostgreSQL
- Docker
- Docker Compose
- psycopg2
- Uvicorn
- python-dotenv

---

## Project Structure

```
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
│   └── database.png
```

---

## Environment Variables

Copy the example environment file.

```
cp .env.example .env
```

Windows Command Prompt

```
copy .env.example .env
```

PowerShell

```
Copy-Item .env.example .env
```

The `.env` file should contain:

```
DATABASE_URL=postgresql://postgres:dev@db:5432/tasks
```

Do **not** commit `.env` to GitHub.

---

## Run the Project

Clone the repository

```bash
git clone https://github.com/dlpallavi35-coder/TaskAPI.git
```

Move into the project

```bash
cd TaskAPI
```

Copy

```
.env.example
```

to

```
.env
```

Start everything

```bash
docker compose up
```

The command starts

- PostgreSQL database
- FastAPI application

Visit

```
http://127.0.0.1:8000/docs
```

to access the Swagger UI.

---

## API Endpoints

| Method | Endpoint | Description | Success Code |
|----------|----------------|-----------------------|-------------|
| GET | / | Root endpoint | 200 |
| GET | /health | Health check | 200 |
| GET | /tasks | Get all tasks | 200 |
| GET | /tasks/{id} | Get task by ID | 200 |
| POST | /tasks | Create task | 201 |
| PUT | /tasks/{id} | Update task | 200 |
| DELETE | /tasks/{id} | Delete task | 204 |

Unknown task IDs return **404 Not Found**.

---

## Example curl Request

Create a new task

```bash
curl -i -X POST http://127.0.0.1:8000/tasks \
-H "Content-Type: application/json" \
-d "{\"title\":\"Learn Docker\"}"
```

Example response

```
HTTP/1.1 201 Created
```

---

## Database Persistence

The PostgreSQL database uses a Docker volume.

After creating tasks,

```bash
docker compose down
```

and then

```bash
docker compose up
```

your tasks remain in the database because Docker preserves the data inside the volume.

---

## Database Screenshot

The screenshot below shows the data stored in the PostgreSQL database.

![Database Screenshot](images/postgres_task.png)

---

## Requirements

Python dependencies are listed in

```
requirements.txt
```

Docker installs these automatically while building the application image.

---

