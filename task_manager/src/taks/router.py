# task_manager\src\taks\router.py

from fastapi import APIRouter, Depends
from .controller import addTask, getTasks, updateTask, delete_task, getTask
from .dtos import TaskCreate, TaskUpdate, TaskResponse
from src.user_account.auth import get_current_user
from .model import Task

router = APIRouter()

@router.post("/", response_model=TaskResponse)
def add(data : TaskCreate, current_user = Depends(get_current_user)):
    return addTask(data, current_user)

@router.get("/", response_model=list[TaskResponse])
def read_task(current_user = Depends(get_current_user)):
    return getTasks(current_user)

@router.put("/{id}", response_model=TaskResponse)
def update_task(id : int, data : TaskUpdate, current_user = Depends(get_current_user)):
    return updateTask(id, data, current_user)

@router.delete("/{id}")
def del_task(id:int, current_user = Depends(get_current_user)):
    return delete_task(id, current_user)

@router.get("/{id}", response_model=TaskResponse)
def get_task(id : int, current_user = Depends(get_current_user)):
    return getTask(id, current_user)
