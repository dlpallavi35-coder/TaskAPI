from fastapi import FastAPI

app = FastAPI()
tasks = [
    {
        "id": 1,
        "title": "Buy Milk",
        "completed": False
    },
    {
        "id": 2,
        "title": "Study FastAPI",
        "completed": True
    }
]
@app.get("/")
def root():
    return {
        "name": "Task API",
        "version": "1.0",
        "endpoints": ["/tasks"]
    }

@app.get("/health")
def health():
    return {
        "status": "ok"
    }
@app.get("/tasks")
def get_tasks():
    return tasks