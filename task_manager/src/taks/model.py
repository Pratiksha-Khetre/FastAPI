# task_manager\src\taks\model.py

from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import date

class Task(SQLModel, table = True):
    id : Optional[int] = Field(default=None, primary_key=True)
    title : str
    description : str
    deadline : date
    priority : str
    user_id : int
