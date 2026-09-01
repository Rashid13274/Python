# Model design
# User Model

from app.db.database import Base
from sqlalchemy import Integer,Column, String, ForeignKey
from sqlalchemy.orm import relationship
class User(Base):
    __tablename__ = "users"
    id = Column(Integer,primary_key=True)
    email = Column(String(100))
    password  = Column(String(100))

    #  task
    task = relationship("Task",back_populates="user", cascade="all, delete" )


# ==================================== task Model ============== #

class Task(Base):
    __tablename__= "tasks"

    id = Column(Integer, primary_key=True)
    title = Column(String(100))
    user_id = Column(Integer, ForeignKey("users.id"))
    user = relationship("User", back_populates="task")
    subtask = relationship("Subtasks", back_populates="task", cascade="all delete")

# ====================== subtasks Model ======================== #
class Subtasks(Base):
    __tablename__="subtasks"
    id = Column(Integer, primary_key=True)
    title = Column(String(100))
    # relationship
    task_id = Column(Integer, ForeignKey("tasks.id"))
    task = relationship("Tasks", back_populates="subtask")