from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy import create_engine, Integer, String, Column, text
from sqlalchemy.orm import sessionmaker, declarative_base, Session

DATABASE_URL = "mysql+pysql://root:root@localhost:3306/testdb2"

# create database if doesn't exist:
def create_db_if_not_exist():
    #connect without specifying database
    temp_engine  = create_engine( "mysql+pysql://root:root@localhost:3306")
    with temp_engine.connect() as connection: 
        connection.execute(text("CREATE DATABASE IF NOT EXISTS testdb2"))
        connection.commit()

create_db_if_not_exist()

engine = create_engine(DATABASE_URL)

# SessionLocal ≈ connection instance / pool handling
sessionLocal = sessionmaker(autocommit=False, autoflush=False, bind = engine)

Base = declarative_base()

#Model
class Item(Base):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    description = Column(String(255))

# Create table (like sync() in Sequilize)
Base.metadata.create_all(bind=engine)


# Dependency Injection:
def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()

app = FastAPI()

"""
1. IMPORT
2. check create_db_if_not_exist fn and then call
3. create engine engine = create_engine(DATABASE_URL)
4. create sessionLocal
5. Base = declarative_base()
6. create model i.e Class for table
8. create table  -> Base.metadat.create_all(base=engine)
9. middleware get_db
10. app = FastApi
"""
#  create Item 
@app.psot("/item")
def createItem(name : str, descritpion:str, db:Session = Depends(get_db)):
    item = Item(name = name, descritpion = descritpion)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@app.get("/item/{item_id}")
def  getItem(item_id: int, db: Session =  Depends(get_db)):
    item = db.query(Item).filter(Item.id == item_id)
    if not item:
        raise HTTPException(status_code=404, detail="item not found")
    
    return item

@app.put("/item/{item_id}")
def update_item(item_id: int, name: str, description:str, db:Session = Depends = get_db)


