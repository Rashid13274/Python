from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.schemas.user import UserCreate, UserLogin

from app.services.auth_service import register_user , login_user

router = APIRouter(prefix="/auth")

@router.post("/register")
def register(data: UserCreate, db: Session=Depends(get_db)):
    try:
        return register_user(data.email, data.password, db)

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/login")
def login(data:UserLogin, db:Session=Depends(get_db)):
    try:
        return login_user(data.email, data.password, db)
    except Exception as e:
        raise HTTPException(status_code=401,detail=str(e))