# task_manager\src\user_account\router.py

from fastapi import APIRouter, HTTPException
from .dtos import UserCreate, UserResponse, userLogin, refreshrequest
from .controller import register_user, login_user
from fastapi import Depends
from .auth import get_current_user
from jose import jwt, JWTError 
from utils.jwt import REFRESH_SECRET_KEY, ALGORITHM, create_token
from sqlmodel import Session, select
from database import engine
from .model import RefreshToken

router = APIRouter()

@router.post("/register", response_model = UserResponse)
def register(user : UserCreate):
    return register_user(user)

@router.post("/login")
def login(user : userLogin):
    return login_user(user)

@router.get("/me", response_model=UserResponse)
def get_me(current_user = Depends(get_current_user)):
    return current_user

@router.post("/refresh")
def refresh_token(data : refreshrequest):

    refresh_token = data.refresh_token

    try :
        payload = jwt.decode(refresh_token, REFRESH_SECRET_KEY, algorithms=[ALGORITHM])

        user_id = payload.get("user_id")

        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid Refresh token")
        
    except JWTError:
        raise HTTPException(status_code=403, detail="Invalid Refresh Toekn")
    
    with Session(engine) as session:
        token_in_db = session.exec(select(RefreshToken).where(RefreshToken.token == refresh_token)).first()

        if not token_in_db:
             raise HTTPException(status_code=401, detail="Refresh token not found")
    
    new_access_token = create_token({"user_id" : user_id})

    return {
        "access_token" : new_access_token,
        "token_type" : "bearer"
    }
