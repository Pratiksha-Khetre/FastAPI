from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator, computed_field
from typing import List, Dict, Optional, Annotated


# Field Used for data validation
# Annotated used for adding metadata


class Patient(BaseModel):
    name : str
    age : int
    email : EmailStr
    LinkedIn : AnyUrl
    height : float
    weight : float
    # weight : Annotated[float ,Field(gt=0, strict=True)]     #strict parameter not allowed to do type conversion
    isMarried : bool = False        # By default value 
    allergies : Optional[List[str]] = None      # Optinal Field (not Mandatory)
    contact : Dict[str, str]

    @field_validator('email')
    @classmethod

    def email_validator(cls, value):

        valid_domains = ['hdfc.com', 'icici.com']

        domain_name = value.split('@')[-1]

        if domain_name not in valid_domains:
            raise ValueError('Value not in valid format')
        
        return value
    
    @field_validator('name')
    @classmethod
     
    def name_validator(cls, value):
        return value.upper()


    # Field validator checks only a single value / field
    # mode = before check the value coercion before script run patient1 = Patient(**patient_info) and vice versa for after

    @field_validator('age')
    @classmethod
    def age_validator(cls, value):
        if 0 < value < 100 :
            return value
        else:
            raise ValueError('Age range should be between 0 and 100')
        
    
    # Model validator check multiple field in the model

    @model_validator(mode='after')
    def emergecy_validator(cls, model):
        if model.age > 60 and 'emergency' not in model.contact:
            raise ValueError("Cant add into model")
        else:
            return model
        
    # Computed field is used to make new data from the existing data (this data is not taken from the user)

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight / (self.height ** 2), 2)
        return bmi

def insert_patient(patient : Patient):
    print(patient.name)
    print(patient.age)
    print("Inserted Successfully")

def update_patient(patient : Patient):
    print(patient.name)
    print(patient.email)
    print(patient.LinkedIn)
    print(patient.age)
    print(patient.weight)
    print(patient.height)
    print("BMI = ", patient.bmi)
    print(patient.isMarried)
    print(patient.allergies)
    print(patient.contact)
    print("Updated Successfully")

patient_info = {'name' : 'Pratiksha', 'age' : 52, 'email' : 'abc1011@hdfc.com', 'LinkedIn' : 'https://linkedin.com', 'weight' : 48.0, 'height' : 1.5, 'isMarried' : False, 'contact': {'email': 'abc@gmail.com', 'phone num': '9284048808'}}

patient1 = Patient(**patient_info)      #validation performs at this stage 

insert_patient(patient1)
update_patient(patient1)