from fastapi import FastAPI, HTTPException
from typing import Optional
from sqlmodel import SQLModel, Field, Session, create_engine, select
from pydantic import BaseModel

app = FastAPI()

DATABASE_URL = "sqlite:///db.sqlite"
engine = create_engine(DATABASE_URL, echo=False)

class Task(SQLModel, table = True):
    id : Optional[int] = Field( default = None, primary_key = True)
    title : str
    description : str
    completed : bool 

class Updated_data(BaseModel):
    title : Optional[str] = None
    description : Optional[str] = None
    completed : Optional[bool] =  None

SQLModel.metadata.create_all(engine)

@app.post("/add-task/")
def addTask(task : Task):
    with Session(engine) as session:
        session.add(task)
        session.commit()
        session.refresh(task)

        return {"Success" : True, "Msg" : "Task Added Successfully"}
    
@app.get("/Show-task")
def show_all():
    with Session(engine) as session:
        task = session.exec(select(Task)).all()
        return task
    
@app.delete("/delete-task/{id}")
def delTask(id : int):
    with Session(engine) as session:
        task = session.get(Task, id)

        if not task:
            return {"Success": False, "Msg" : "Task is not found"}
        
        session.delete(task)
        session.commit()

        return {"Success":True , "Msg":"Deleted Successfully !!"}

@app.put("/update-task/{id}")
def updataTask(id : int, updated : Updated_data):
    with Session(engine) as session:
        task = session.get(Task, id)

        if not task:
            raise HTTPException(status_code=404, detail="Task Not Found")
        
        if updated.title:
            task.title = updated.title

        if updated.description:
            task.description = updated.description

        if updated.completed is not None:
            task.completed = updated.completed

        session.commit()
        session.refresh(task)

        return {"Success":True, "msg":"Task Updated Successfully !!"}
    
@app.get("/get-by-id/{id}")
def getByID(id : int):
    with Session(engine) as session:
        task = session.get(Task, id)

        if not task:
            raise HTTPException(status_code=404, detail="Task Not Found")
        
        return task