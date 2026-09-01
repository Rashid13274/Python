import hashlib
from jose import jwt
from datetime import datetime, timedelta, timezone
from passlib.context  import CryptContext

def hash_password(password:str):
    return hashlib.sha256(password.encode()).hexdigest()


def verify_password(enteredPassword, hashed):
    return hash_password(enteredPassword) == hashed



"""
What this line actually does
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

This comes from Passlib and is used to:

Hash passwords before storing in DB
Verify passwords during login

👉 It is equivalent to using bcrypt in Node.js:
"""
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# 🔁 like jwt.sign()
SECRET_KEY = "secret"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

def create_access_token(data):
    to_encode = data.copy() # Make a copy of the data (e.g., {"user_id": 123})
    
      # Set the token's expiration time
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES) # It adds an expiration time (in this case, 60 minutes from now).
    # Add expiration info to the payload
    to_encode.update({"exp":expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)