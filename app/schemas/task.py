#  Schemas (DTO like NestJS)
# Pydantic = DTO validation (like clas
from pydantic import BaseModel

class Task(BaseModel):
    title:str


class SubTask(BaseModel):
    title:str
    task_id: int