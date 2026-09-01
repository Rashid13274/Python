from sqlalchemy import Column, Integer, String, text, ForeignKey
from sqlalchemy.orm import relationship
from app.db.database import Base

class Task(Base):
    __tablename__= "tasks"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), unique=True)

    user_id = Column(Integer,ForeignKey("users.id"))
    user = relationship("User", back_populates="task")
    subtask  = relationship("Subtask", back_populates="task",cascade="all, delete")
    