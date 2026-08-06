# Task API

A simple REST API built using FastAPI to manage tasks in memory.

## Features

- View all tasks
- View a task by ID
- Create a new task
- Update an existing task
- Delete a task
- Health check endpoint
- In-memory storage (no database)

## Technologies Used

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

4. Activate the virtual environment (Windows):

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install fastapi uvicorn
```

## Run the Application

```bash
uvicorn main:app --reload
```

Open your browser and visit:

```
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Root endpoint |
| GET | /health | Health check |
| GET | /tasks | Get all tasks |
| GET | /tasks/{task_id} | Get a task by ID |
| POST | /tasks | Create a new task |
| PUT | /tasks/{task_id} | Update a task |
| DELETE | /tasks/{task_id} | Delete a task |