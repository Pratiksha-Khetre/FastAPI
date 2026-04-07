# task_manager\src\taks\dtos.py

from pydantic import BaseModel
from datetime import date
from typing import Optional

class TaskCreate(BaseModel):
    title : str
    description : str
    deadline : date
    priority : str

class TaskUpdate(BaseModel):
    title : Optional[str] = None
    description : Optional[str] = None
    deadline : Optional[date] = None
    priority : Optional[str] = None    

class TaskResponse(BaseModel):
    id :int
    title : str
    description : str
    deadline : date
    priority : str