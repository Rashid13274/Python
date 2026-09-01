from sqlalchemy import Column,Integer,String,ForeignKey
from sqlalchemy.orm import relationship
from app.db.database import Base


class Subtask(Base):
    __tablename__="subtasks"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100))
    task_id = Column(Integer, ForeignKey("tasks.id"))
    
    task = relationship("Task", back_populates="subtask")

