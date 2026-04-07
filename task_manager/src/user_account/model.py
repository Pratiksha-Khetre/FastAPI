# task_manager\user_account\model.py

from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class User(SQLModel, table= True):
    id : Optional[int] = Field(default=None, primary_key = True)
    name : str
    username : str = Field(index=True, unique=True)
    hashed_pass : str = Field(nullable = False)

class RefreshToken(SQLModel, table = True):
    id : Optional[int] = Field(default=None, primary_key=True)
    token : str
    user_id : int
    created_at : datetime = Field(default_factory=datetime.utcnow)