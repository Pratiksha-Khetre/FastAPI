# task_manager\database.py

from sqlmodel import SQLModel, Field, create_engine

DATABASE_URL = "sqlite:///db.sqlite"

engine = create_engine(DATABASE_URL, echo=False)

def create_db():
    SQLModel.metadata.create_all(engine)