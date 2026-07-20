from fastapi import FastAPI
import pyroscope
import threading
import time
from datetime import datetime

# ---------------------------------------
# PYROSCOPE CONFIG
# ---------------------------------------
pyroscope.configure(
    application_name="python-task-manager",
    server_address="http://pyroscope:4040",
    tags={
        "env": "dev",
        "version": "1.0"
    }
)

# ---------------------------------------
# FASTAPI APP
# ---------------------------------------
app = FastAPI()

tasks = []

# ---------------------------------------
# BACKGROUND MONITOR
# ---------------------------------------
def background_worker():
    while True:

        # Simulate CPU work
        total = 0
        for i in range(100000):
            total += i * i

        time.sleep(5)

threading.Thread(target=background_worker, daemon=True).start()

# ---------------------------------------
# HOME API
# ---------------------------------------
@app.get("/")
def home():
    return {
        "message": "Task Manager Running"
    }

# ---------------------------------------
# ADD TASK
# ---------------------------------------
@app.post("/add-task")
def add_task(task: str, priority: str = "Medium"):

    # Simulate CPU load
    total = 0
    for i in range(200000):
        total += i * i

    item = {
        "task": task,
        "priority": priority,
        "status": "Pending",
        "created": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    tasks.append(item)

    return {
        "message": "Task Added",
        "task": item
    }

# ---------------------------------------
# GET TASKS
# ---------------------------------------
@app.get("/tasks")
def get_tasks():
    return tasks

# ---------------------------------------
# COMPLETE TASK
# ---------------------------------------
@app.put("/complete-task/{task_id}")
def complete_task(task_id: int):

    if task_id >= len(tasks):
        return {"error": "Task not found"}

    tasks[task_id]["status"] = "Completed"

    return {
        "message": "Task Completed",
        "task": tasks[task_id]
    }

# ---------------------------------------
# HEALTH CHECK
# ---------------------------------------
@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
