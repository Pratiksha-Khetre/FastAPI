from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
from sqlmodel import SQLModel, Field, create_engine, Session, select

app= FastAPI()

# Database Setup
DATABASE_URL = "sqlite:///db.sqlite"
engine = create_engine(DATABASE_URL, echo= True)

# Create Table
class Patient(SQLModel, table=True):
    id : Optional[int] = Field(default = None, primary_key = True)
    name : str
    age : int


# Create Database
SQLModel.metadata.create_all(engine)


@app.post("/add-patient/")
def addPatient(patient : Patient):
    with Session(engine) as session:
        session.add(patient)
        session.commit()
        session.refresh(patient)       #with Session(engine) as session:

        return{
            "Success " : True,
            "data" : patient
        }

@app.get("/get-patient/{id}")
def getPatient(id :int):
    with Session(engine) as session:
        patient = session.get(Patient, id)

        if not patient:
            return {"success" : False, "Msg" : "Patient Not found"}
        
        return patient


@app.get("/all-patients")
def allPatients():
    with Session(engine) as session:
        patients = session.exec(select(Patient)).all()
        return patients
    

@app.delete("/delete-patient/{id}")
def delPatient(id : int):
    with Session(engine) as session:
        patient = session.get(Patient, id)

        if not patient:
            return {"Error" : "Patient Not found to delete"}
        
        session.delete(patient)
        session.commit()

        return {"success" : True , "Msg" : "Patient deleted successfully !!"}


@app.put("/update-patient/{id}")
def updatePatient(id : int, new_age : int):
    with Session(engine) as session:
        patient = session.get(Patient, id)

        if not patient:
            return {"Error" : "Patient Not found to update"}
        
        patient.age = new_age
        session.add(patient)        # optional but good practice
        session.commit()
        session.refresh(patient)        # get updated data

        return {"success" : True, "msg" : "Patient updated successfully !!"}