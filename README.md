# Task API

A simple REST API built with FastAPI for managing tasks.

## Features

- Get all tasks
- Get a task by ID
- Create a new task
- Update an existing task
- Health check endpoint

## Tech Stack

- Python
- FastAPI
- Uvicorn

## Installation

1. Clone the repository:

```bash
git clone https://github.com/dlpallavi35-coder/TaskAPI.git
```

2. Move into the project:

```bash
cd TaskAPI
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment:

**Windows**

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install fastapi uvicorn
```

## Run the application

```bash
uvicorn main:app --reload
```

Open:

```
http://127.0.0.1:8000/docs
```

to test the API.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Root endpoint |
| GET | /health | Health check |
| GET | /tasks | Get all tasks |
| GET | /tasks/{task_id} | Get a task by ID |
| POST | /tasks | Create a task |
| PUT | /tasks/{task_id} | Update a task |

## Author

Pallavi