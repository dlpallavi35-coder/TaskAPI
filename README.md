# Task API

A simple REST API built using **FastAPI** and **SQLite** to manage tasks. The API supports full CRUD (Create, Read, Update, Delete) operations, and all task data is stored in a SQLite database so it persists even after the server is restarted.

## Features

* View all tasks
* View a task by ID
* Create a new task
* Update an existing task
* Delete a task
* Health check endpoint
* SQLite database storage
* Automatic database and table creation on first run

## Technologies Used

* Python
* FastAPI
* SQLite
* Uvicorn

## Why SQLite?

SQLite was chosen because it is a lightweight, serverless database that requires no separate installation or database server. It stores all data in a single file, making it simple to use for small projects and ideal for learning SQL and backend development.

## Database Location

The application automatically creates the database file:

```
tasks.db
```

The database file is stored in the project root directory (the same folder as `main.py`).

If the database or table does not exist, the application creates them automatically when the server starts.

## Installation

1. Clone the repository:

```bash
git clone https://github.com/dlpallavi35-coder/TaskAPI.git
```

2. Move into the project directory:

```bash
cd TaskAPI
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment (Windows):

```bash
venv\Scripts\activate
```

5. Install the required packages:

```bash
pip install fastapi uvicorn
```

## Run the Application

Start the server using:

```bash
uvicorn main:app --reload
```

The application automatically creates:

* `tasks.db`
* `tasks` table (if it does not already exist)
* Three sample tasks (only on the first run)

Open your browser and visit:

```
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint         | Description       |
| ------ | ---------------- | ----------------- |
| GET    | /                | Root endpoint     |
| GET    | /health          | Health check      |
| GET    | /tasks           | Get all tasks     |
| GET    | /tasks/{task_id} | Get a task by ID  |
| POST   | /tasks           | Create a new task |
| PUT    | /tasks/{task_id} | Update a task     |
| DELETE | /tasks/{task_id} | Delete a task     |

## Example SQL Query

The following SQL query was executed using DB Browser for SQLite:

```sql
SELECT * FROM tasks;
```

## Database Screenshot


![Database Screenshot](images/database.png)
## PostgreSQL in Docker

Run the PostgreSQL database using Docker:

```bash
docker run --name taskdb -e POSTGRES_PASSWORD=dev -e POSTGRES_DB=tasks -p 5432:5432 -v taskdata:/var/lib/postgresql/data -d postgres:17
```