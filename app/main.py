from fastapi import FastAPI
from app.db.database import Base, engine
from app.routes import auth, task

app = FastAPI()

# Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(task.router)

