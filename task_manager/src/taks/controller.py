# task_manager\src\taks\controller.py

from fastapi import HTTPException
from sqlmodel import Session, select
from .dtos import TaskCreate, TaskResponse, TaskUpdate
from database import engine
from .model import Task

def addTask(task : TaskCreate, current_user):
    with Session(engine) as session:
        t = session.exec(select(Task).where(Task.title == task.title)).first()

        if t:
            raise HTTPException(status_code=400, detail="Task Already Exist")
        
        new_task = Task(
            title = task.title,
            description = task.description,
            deadline = task.deadline,
            priority = task.priority,
            user_id = current_user.id
        )

        session.add(new_task)
        session.commit()
        session.refresh(new_task)

        return new_task

def updateTask(id : int, task : TaskUpdate, current_user):
    with Session(engine) as session:
        t = session.get(Task, id)

        if not t:
            raise HTTPException(404, "Task not found")
        
        if t.user_id != current_user.id:
            raise HTTPException(403, "Not allowed")

        if task.title:
            t.title = task.title

        if task.description:
            t.description = task.description

        if task.priority:
            t.priority = task.priority

        if task.deadline:
            t.deadline = task.deadline

        session.add(t)
        session.commit()
        session.refresh(t)

        return t


def getTasks(current_user):
    with Session(engine) as session:

        tasks = session.exec(select(Task).where(Task.user_id == current_user.id)).all()

        return tasks
    

def delete_task(id : int, current_user):
    with Session(engine) as session:

        t = session.get(Task, id)

        if not t:
            raise HTTPException(status_code=403, detail="Task is not found to delete")
        
        if t.user_id != current_user.id:
            raise HTTPException(status_code=400, detail="Not Authorized")
        
        session.delete(t)
        session.commit()

        return {"msg" : "Deleted Successfully !!"}


def getTask(id : int , current_user):
    with Session(engine) as session:
        t = session.exec(select(Task).where(Task.id == id and current_user.id == Task.user_id)).first()

        if not t:
            raise HTTPException(status_code=404, detail="Task not Exist")
        
        return t