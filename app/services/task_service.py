from sqlalchemy.orm import Session
from app.models.task import Task
from app.models.subtask import Subtask

def create_task(db: Session, user_id: int, title: str):
    task = Task(title=title, user_id=user_id)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def create_subtask(task_id: int, title:str, db: Session):
    subtask = Subtask(title=title, task_id = task_id)
    db.add(subtask)
    db.commit()
    db.refresh(subtask)
    return subtask


"""
What it does
Start building a query
Fetch tasks only for this user
"""
def get_tasks(db, user_id:int, skip=0, limit=10, search=None):
    query = db.query(Task).filter(Task.user_id == user_id)
      # 🔍 search (LIKE query)

    if search:
        query = query.filter(Task.title.ilike(f"%{search}%"))  # case-insensitive

    return query.offset(skip).limit(limit).all()
