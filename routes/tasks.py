from fastapi import APIRouter, HTTPException
from models import Task
from database import get_connection

router = APIRouter()


@router.post("/tasks")
def create_task(task: Task):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO tasks (title, description, status, priority, due_date)
        VALUES (?, ?, ?, ?, ?)
        """,
        (task.title, task.description, task.status, task.priority, task.due_date)
    )

    conn.commit()
    conn.close()

    return {"message": "Task created successfully"}


@router.get("/tasks")
def get_tasks():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks") #trae todas las tareas

    tasks = cursor.fetchall()

    conn.close()

    return tasks


@router.get("/tasks/{task_id}")
def get_task(task_id: int):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM tasks WHERE id = ?",
        (task_id,)
    )

    task = cursor.fetchone()

    conn.close()

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return task


@router.put("/tasks/{task_id}")
def update_task(task_id: int, task: Task):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE tasks
        SET title = ?, description = ?, status = ?, priority = ?, due_date = ?
        WHERE id = ?
        """,
        (task.title, task.description, task.status, task.priority, task.due_date, task_id)
    )

    conn.commit()
    conn.close()

    return {"message": "Task updated successfully"}


@router.delete("/tasks/{task_id}")
def delete_task(task_id: int):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )

    conn.commit()
    conn.close()

    return {"message": "Task deleted successfully"}