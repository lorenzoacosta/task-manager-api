from pydantic import BaseModel
from datetime import date


class Task(BaseModel):
    title: str
    description: str
    priority: str
    due_date: date
    status: str = "pending"