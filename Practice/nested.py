from pydantic import BaseModel

class Address(BaseModel):
    city : str
    state : str
    pin : int

class Patient(BaseModel):
    name : str
    age : int
    gender : str
    address : Address

# def patient_info(patient : Patient):
#     print(patient.name)
#     print(patient.age)
#     print(patient.gender)
#     print(patient.address.pin)

Address_dict = {'city' : 'Pune', 'state' : 'MH', 'pin' : 413801}

address1 = Address(**Address_dict)

Patient_dict = {'name' : 'Pratiksha' , 'age' : 20, 'gender': 'female', 'address':address1}

patient1 = Patient(**Patient_dict)

# Exporting information as a Dictionary
# include give acessbility to export only those feature which are passed in include .... exclude works vice versa
# temp = patient1.model_dump(include=['name'])
# temp = patient1.model_dump(exclude={Address : ['state']})
print(temp)
print(type(temp))

# Exporting information as a JSON
# temp2 = patient1.model_dump_json()
# print(temp2)
# print(type(temp2))

# patient_info(patient1)

# Benifits
'''
    1. better organization of data
    2. code reusability
    3. readability
    4. Automatic validation
'''