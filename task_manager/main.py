# task_manager\main.py

from fastapi import FastAPI
from src.user_account.router import router as user_router
from src.taks.router import router as task_router
from database import create_db


app = FastAPI()

create_db()

app.include_router(user_router, prefix="/user")
app.include_router(task_router, prefix="/tasks")