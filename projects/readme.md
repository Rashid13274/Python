Below is a **minimal FastAPI CRUD app using MySQL**, with **inline comments comparing to Express/NestJS** so you can map concepts quickly.

# create a sepertate environemnt:  python -m venv myenv
# Activate the environment: 
1. .\myenv\Scripts\activate
pip list
2. deactivate  [ deactivate the env. ]
---

## 📦 Install deps

```bash
pip install fastapi uvicorn sqlalchemy pymysql python-dotenv
```

---

## 🧱 File: `main.py`

```python id="fastapi_crud_mysql"
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base, Session

# -----------------------------
# 🔌 DB CONFIG (like connecting MySQL in Express using mysql2/sequelize)
# -----------------------------
DATABASE_URL = "mysql+pymysql://root:password@localhost:3306/testdb"

engine = create_engine(DATABASE_URL)

# SessionLocal ≈ connection instance / pool handling
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base ≈ like defining schema layer (Mongoose schema / Sequelize model base)
Base = declarative_base()

# -----------------------------
# 📘 MODEL (like Mongoose schema / Sequelize model)
# -----------------------------
class Item(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    description = Column(String(255))

# Create table (like sync() in Sequelize)
Base.metadata.create_all(bind=engine)

# -----------------------------
# ⚙️ DEPENDENCY (like middleware in Express)
# -----------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db   # like next() in middleware
    finally:
        db.close()

# -----------------------------
# 🚀 APP INIT (like express())
# -----------------------------
app = FastAPI()

# -----------------------------
# ➕ CREATE ITEM (POST)
# -----------------------------
@app.post("/items")
def create_item(name: str, description: str, db: Session = Depends(get_db)):
    # Depends(get_db) ≈ injecting DB like middleware/req.db in Express

    item = Item(name=name, description=description)
    db.add(item)
    db.commit()
    db.refresh(item)

    return item

# -----------------------------
# 📥 READ ALL (GET)
# -----------------------------
@app.get("/items")
def get_items(db: Session = Depends(get_db)):
    # db.query ≈ Model.find() in Mongoose / findAll() in Sequelize
    return db.query(Item).all()

# -----------------------------
# 📥 READ ONE (GET)
# -----------------------------
@app.get("/items/{item_id}")
def get_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(Item).filter(Item.id == item_id).first()

    if not item:
        # HTTPException ≈ res.status(404).json() in Express
        raise HTTPException(status_code=404, detail="Item not found")

    return item

# -----------------------------
# ✏️ UPDATE (PUT)
# -----------------------------
@app.put("/items/{item_id}")
def update_item(item_id: int, name: str, description: str, db: Session = Depends(get_db)):
    item = db.query(Item).filter(Item.id == item_id).first()

    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    item.name = name
    item.description = description

    db.commit()
    db.refresh(item)

    return item

# -----------------------------
# ❌ DELETE
# -----------------------------
@app.delete("/items/{item_id}")
def delete_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(Item).filter(Item.id == item_id).first()

    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    db.delete(item)
    db.commit()

    return {"message": "Deleted successfully"}
```

---

## ▶️ Run server

```bash
uvicorn main:app --reload
```
- here main is file name , you can replace with any file. like uvicorn abc:app --relod
Open:

```
http://127.0.0.1:8000/docs
```
👉 Swagger UI (auto-generated, unlike Express where you need Swagger setup manually)

---

## 🧠 Quick Mapping (VERY IMPORTANT for you)

| FastAPI             | Express/NestJS                |
| ------------------- | ----------------------------- |
| `FastAPI()`         | `express()`                   |
| `@app.get/post`     | `app.get/post`                |
| `Depends(get_db)`   | middleware / injected service |
| SQLAlchemy Model    | Mongoose / Sequelize model    |
| `db.query()`        | `.find()` / `.findAll()`      |
| `HTTPException`     | `res.status().json()`         |
| Auto docs (`/docs`) | Swagger setup manually        |

---

## ⚡ What you just learned

* FastAPI uses **dependency injection instead of middleware chains**
* ORM (SQLAlchemy) replaces Mongoose
* Routes look similar but cleaner
* Built-in validation/docs are stronger than Express

---

## 🚀 Next Step (recommended)

If you want to level this up:

* Add **Pydantic schemas (like DTO in NestJS)**
* Add **JWT auth**
* Add **relationships (Task → SubTask)**
