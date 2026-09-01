from fastapi import APIRouter, Query, HTTPException, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.schemas.task import Task,SubTask
from app.core.deps import get_current_user
from app.services.task_service import create_task, create_subtask, get_tasks

router = APIRouter(prefix="/task")



"""

Why user_id is needed

Look at your model:

user_id = Column(Integer, ForeignKey("users.id"))

👉 This means:

Every task must belong to a specific user
Like in Node:
task.userId = req.user.id
✅ Correct way (after JWT)

You already created this:

user = Depends(get_current_user)

👉 This gives you the logged-in user

✅ Fix your route
@router.post("/")
def create(
    data: TaskCreate,
    db: Session = Depends(get_db),
    user = Depends(get_current_user)
):
    return create_task(db, user.id, data.title)
🔍 What is happening here
This line:
user = Depends(get_current_user)

👉 FastAPI will:

Read token from header
Decode JWT
Fetch user from DB
Inject user into this variable
🧠 Express Equivalent
app.post("/tasks", authMiddleware, (req, res) => {
    createTask(req.user.id, req.body.title)
})
"""
@router.post("/")
def create(
    data: Task,
    db: Session = Depends(get_db),
    user = Depends(get_current_user)):   # 🔥 middleware injection
    return create_task(db, user.id, data.title)

@router.post("/subtask")
def create_subtask_route(data:SubTask,   db: Session = Depends(get_db)):
    return create_subtask(data.task_id, data.title, db)

@router.get("/")
def list_tasks(skip: int = 0, limit:int  = 10, search:str = Query(None), db : Session = Depends(get_db), user = Depends(get_current_user)):
    return  get_tasks(db, user.id, skip, limit, search)
