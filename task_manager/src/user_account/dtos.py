# task_manager\user_account\dtos.py

from pydantic import BaseModel

class UserCreate(BaseModel):
    name : str
    username : str
    password : str 

class UserResponse(BaseModel):
    id : int
    name : str
    username : str
    
class userLogin(BaseModel):
    username : str
    password : str

class refreshrequest(BaseModel):
    refresh_token : str