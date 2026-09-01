from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,Session, declarative_base

DATABASE_URL = "mysql+pymysql://root:root@127.0.0.1:3306/task_management_python"

# engine


engine = create_engine(DATABASE_URL)
with engine.connect() as conn:
    print("Connected successfully!")

# sessionLocal
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base
Base = declarative_base()

#  dependency injection:
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
    
    