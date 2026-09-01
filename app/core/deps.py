from fastapi import Depends, Header, HTTPException
from jose import jwt
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.models.user import User
from app.core.security import SECRET_KEY, ALGORITHM
# def get_current_user(token: str, db: Session = Depends(get_db)):
#     try:
#         payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
#         user_id = payload.get("user_id")

#         user = db.query(User).filter(User.id == user_id).first()
#         if not user:
#             raise Exception()

#         return user

#     except:
#         raise HTTPException(status_code=401, detail="Unauthorized")
"""
🔁 Flow
1. Login → get JWT
2. Send token in header
3. Depends(get_current_user) runs
4. User injected into route
5. Route uses user.id
"""


def get_current_user(authorization: str = Header(...), db: Session = Depends(get_db)):
    try:
        token = authorization.split(" ")[1]  # Bearer token
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("user_id")

        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(status_code=401, detail="Unauthorized")
        
        return user
    
    except:
        raise HTTPException(status_code=401, message="Unauthorized")

