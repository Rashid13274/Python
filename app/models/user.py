from sqlalchemy import Column, Integer,String, text
from sqlalchemy.orm import relationship
from app.db.database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email= Column(String(100),unique=True,index=True)
    password = Column(String(100), unique=True)

    # Define a relationship between this model and the "Task" model
    task = relationship(
        "Task",                  # The related model's class name
        back_populates="user",   # Matches the 'user' relationship defined in the Task model
        cascade="all, delete"    # If a user is deleted, all their related tasks are also deleted
    )

