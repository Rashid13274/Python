# # python id="fastapi_crud_mysql"
# from fastapi import FastAPI, Depends, HTTPException
# from sqlalchemy import create_engine, Column, Integer, String, text
# from sqlalchemy.orm import sessionmaker, declarative_base, Session


# # DB setup
# DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/testdb"

# # Create database if it doesn't exist
# def create_db_if_not_exists():
#     # Connect without specifying database
#     temp_engine = create_engine("mysql+pymysql://root:root@localhost:3306")
#     with temp_engine.connect() as connection:
#         connection.execute(text("CREATE DATABASE IF NOT EXISTS testdb"))
#         connection.commit()

# create_db_if_not_exists()

# engine = create_engine(DATABASE_URL)

# # SessionLocal ≈ connection instance / pool handling

# SessionLocal  = sessionmaker(autocommit = False, 
#                              autoflush=False, bind=engine)

# # Base ≈ like defining schema layer (Mongoose schema / Sequelize model base)
# Base = declarative_base()

# # -----------------------------
# # 📘 MODEL (like Mongoose schema / Sequelize model)
# # -----------------------------

# class Item(Base):
#     __tablename__ = "items"
#     id = Column(Integer, primary_key= True, index= True)
#     name = Column(String(100))
#     description = Column(String(255))

# # Create table (like sync() in Sequelize)
# Base.metadata.create_all(bind=engine)

# # -----------------------------
# # ⚙️ DEPENDENCY (like middleware in Express)
# # -----------------------------
# def get_db():
#     db = SessionLocal()
#     try:
#         yield db   # like next() in middleware
#     finally:
#         db.close()

# # -----------------------------
# # 🚀 APP INIT (like express())
# # -----------------------------

# app = FastAPI()

# # -----------------------------
# # ➕ CREATE ITEM (POST)
# # -----------------------------
# @app.post("/items")
# def create_items(name:str, description:str, db: Session = Depends(get_db)):
#     item = Item(name = name, description = description)
#     db.add(item)
#     db.commit()
#     db.refresh(item)
#     return item


# @app.get("/items")
# def get_items(db:Session = Depends(get_db)):
#     return db.query(Item).all()



# @app.get("/items/{item_id}")
# def get_item(item_id: int, db: Session = Depends(get_db)):
#     item =  db.query(Item).filter(Item.id == item_id).first()

#     if not item:
#         # HttpException res.status(404).json() in express
#         raise HTTPException(status_code = 404, detail="Item not found")
    
#     return item

# @app.put("/items/{item_id}")
# def update_item(item_id: int, name: str, description:str, db: Session=Depends(get_db)):
#     item = db.query(Item).filter(Item.id == item_id).first()

#     if not item:
#         raise HTTPException(status_code=404, detail="item not found!")
    
#     item.name = name
#     item.description = description

#     db.commit()
#     db.refresh(item)

#     return item

# #  Delete 
# @app.delete("/items/{item_id}")
# def delete_item(item_id: int, db:Session=Depends(get_db)):
#     item = db.query(Item).filter(Item.id == item_id).first()    

#     if not item:
#         raise HTTPException(status_code = 404, detail="item not found")
    
#     db.delete(item)
#     db.commit()
    
#     return {"message": "Item deleted successfully"}
    


# =====================================================================================  #

# create a crud application in python.
# import the package
from fastapi  import FastAPI, Depends, HTTPException
from sqlalchemy  import create_engine, Column, Integer, String, text
from sqlalchemy.orm  import declarative_base, sessionmaker,Session

# Database Url
# DATABASE_URL = "mysql+pysql://root:root@localhost:3306/python_crud_db"
DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/python_crud_db"
# create engine
engine = create_engine(DATABASE_URL)

# create sessionLocal
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# define   Item class(table) [Model]
class Item(Base):
    __tablename__="items"

    id = Column(Integer, primary_key=True)
    title =Column(String(100), unique=True)
    description = Column(String(250))

# Create table (like sync() in Sequelize)
Base.metadata.create_all(bind=engine)

# create db middleware
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# initialize app
app = FastAPI()

@app.post("/item")
def create_item(title:str, description: str, db:Session = Depends(get_db) ):

    item = Item(title = title, description = description)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@app.get("/items")
def get_items(db: Session = Depends(get_db)):
    items = db.query(Item).filter(Item).all()
    return items

@app.get("/item/{item_id}")
def get_item(item_id : int, db : Session = Depends(get_db)):
    item = db.query(Item).filter(Item.id == item_id).first()
    try:
        if not item:
            raise HTTPException(status_code=404, detail="item not found")
        return item
    except:
            raise HTTPException(status_code=500, detail="something went wrong !")
    

@app.put("/item/{item_id}")
def update_item(item_id : int, title:str, description:str, db : Session = Depends(get_db)):
    item = db.query(Item).filter(Item.id == item_id).first()
    try:
        if not item:
            raise HTTPException(status_code=404, detail="item not found")
        item.title = title
        item.description = description
        db.commit()
        db.refresh(item)
        return item
    except:
            raise HTTPException(status_code=500, detail="something went wrong !")
    
@app.delete("/item/{item_id}")
def delete_item(item_id : int, db : Session = Depends(get_db)):
    item = db.query(Item).filter(Item.id == item_id).first()
    try:
        if not item:
            raise HTTPException(status_code=404, detail="item not found")
        db.delete(item)
        db.commit()
        return {"message": "item got successfully deleted"}
    except:
            raise HTTPException(status_code=500, detail="something went wrong !")
    
    
    





