from fastapi import Depends, HTTPException, status
from sqlmodel import Session
from database import engine
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from utils.jwt import verify_token
from src.user_account.model import User

# This creates a simple Bearer token system
security = HTTPBearer()


def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    
    # Extract token from "Authorization: Bearer <token>"
    token = credentials.credentials
    print("TOKEN RECEIVED:", token)   # 👈 ADD

    payload = verify_token(token)
    print("PAYLOAD:", payload) 

    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token"
        )
    
    user_id = payload.get("user_id")

    with Session(engine) as session:
        user = session.get(User, user_id)

        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        
        return user

