# task_manager\src\user_account\controller.py

from sqlmodel import Session, select
from fastapi import HTTPException
from .model import User, RefreshToken
from .dtos import UserCreate
from .dtos import userLogin
from database import engine
from passlib.context import CryptContext
from utils.jwt import create_token, create_refresh_token

pwd_context = CryptContext(schemes=["bcrypt"], deprecated = 'auto')

def hash_pass(password : str):
    return pwd_context.hash(password[:72])

def verify_pass(plain, hashed):
    return pwd_context.verify(plain, hashed)

def register_user(user : UserCreate):
    with Session(engine) as session:
        existed_user = session.exec(select(User).where(User.username == user.username)).first()

        if existed_user:
            raise HTTPException("User already exist")
        
        new_user = User(
            name = user.name,
            username = user.username,
            hashed_pass = hash_pass(user.password)
        )

        session.add(new_user)
        session.commit()
        session.refresh(new_user)

        return new_user
    
def login_user(data : userLogin):
    with Session(engine) as session:

        user = session.exec(select(User).where(User.username == data.username)).first()

        if not user:
            raise HTTPException(status_code=400, detail="Username not exists")
        
        if not verify_pass(data.password , user.hashed_pass):
            raise HTTPException(status_code=400, detail="Password is incorrect")
        
        acess_token = create_token(data = {"user_id" : user.id})
        refresh_token = create_refresh_token(data= {"user_id" : user.id})

        db_token = RefreshToken (
            token = refresh_token,
            user_id = user.id
        )

        session.add(db_token)
        session.commit()

        return {
            "access token" : acess_token,
            "refresh token" : refresh_token,
            "token_type" : "bearer"
        }