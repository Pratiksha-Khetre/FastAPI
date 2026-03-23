from fastapi import FastAPI, status
from typing import List
from pydantic import BaseModel, field_validator, Field

app = FastAPI()

Patients = []

class Patient(BaseModel):
    id : int
    name : str
    age : int
    allergies : List[str]
    phone_no : int

class Patientresponse(BaseModel):
    success : bool
    msg : str


@app.post("/add-patient")
def addPatient(patient : Patient):
    for p_id in Patients:
        if p_id.id == patient.id:
            return {"success" : False, "message" : "Patient Already Exist"}
    Patients.append(patient)
    return {"success" : True, "message" : "Patient Added Successfully"}, status.HTTP_200_OK


@app.get("/get-patient/{id}/")
def getPatient(id : int):
    for P_id in Patients:
        if P_id.id == id:
            return P_id

    return {"success" : False, "message" : "Patient Not found"}, status.HTTP_404_NOT_FOUND


@app.delete("/delete-patient/{id}/")
def deletePatient(id : int):
    for p_id in Patients:
        if p_id.id == id:
            Patients.remove(p_id)
            return {"success" : True, "message" : "Patient Deleted Successfully"}, status.HTTP_200_OK
    return {"success" : False, "message" : "Patient Not found"}, status.HTTP_404_NOT_FOUND

@app.put("/update-patient/{id}")
def updatePatient(id : int, new_age : int):
    for p_id in Patients:
        if p_id.id == id:
            p_id.age = new_age
            return {"success" : True, "message" : "Age Updated Successfully"}, status.HTTP_200_OK
    return {"success" : False, "message" : "Patient Not found"}, status.HTTP_404_NOT_FOUND


@app.get("/patients")
def showAll():
    return Patients