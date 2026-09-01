# packages:
- pip install fastapi sqlalchemy pymyql uvicorn
- pip install python-jose passlib[bcrypt]
- pip install alembic
- pip install cryptography

### To Activate the Environemnt ->
``` .\myenv\Scripts\Activate.ps1 ```
### To Activate the Environemnt ->
 - type ``` deactivate ```

# ====================== Create A New Database User for This Project (OPTIONAL)================= #
```SQL
CREATE USER 'appuser'@'localhost' IDENTIFIED BY 'password123';
GRANT ALL PRIVILEGES ON task_management_python.* TO 'appuser'@'localhost';
FLUSH PRIVILEGES;
```
# ====================== Create A New Database User for This Project (OPTIONAL)================= #


# ========================== Migration =========================================#
# STEP 2: ->  Initialize  alembic 
``` alembic init alembic ```  # make sure you run where main.py is located, here inside app directory

# STEP 3:  alembic/env.py ->  Find this line: target_metadata = None and replace with below 
from app.db.database import Base

# IMPORTANT: ->  import ALL models so Alembic can detect them
from app.models.user import User
from app.models.task import Task
from app.models.subtask import SubTask

``` target_metadata = Base.metadata ```

# STEP 4: -> REMOVE this line  from  main.py
``` Base.metadata.create_all(bind=engine) ```

# STEP 5: ->  Create First Migration
### make sure your file structure should be : -> 
- alembic.ini
- alembic/
- app/

Run:
``` alembic revision --autogenerate -m "initial tables" ```
* This will create:
- users table
- tasks table
- subtasks table

# STEP 6: -> Apply Migration
``` alembic upgrade head ```

### make sure your file structure should be -> 
- alembic.ini
- alembic/
- app/
# ========================== Migration ============================================#

# ========================== RUN THE APPLICATION ============================================#

# Step 1: ->  Create Migration
```alembic revision --autogenerate -m "initial tables" ```
# Step 2: -> Apply Migration
``` alembic upgrade head```
# Step 3: -> Start FastAPI App
``` python -m uvicorn app.main:app --reload ```

# Test Api using: http://127.0.0.1:8000/task

# full API documentation available at http://127.0.0.1:8000/docs

#  __init__.py
✅ Manually create __init__.py files (empty is fine)
- Purpose: Makes a directory a Python package, allowing you to import modules from that directory

app/
├── __init__.py          ← Makes 'app' a package
├── core/
│   └── __init__.py      ← Makes 'core' a package
└── models/
    └── __init__.py

## Without these, Python can't find from app.core.security import ... ## 

# ========================== RUN THE APPLICATION ============================================#



app/
 ├── main.py
 ├── db/
 │    └── database.py
 ├── models/
 │    ├── user.py
 │    ├── task.py
 │    └── subtask.py
 ├── schemas/
 │    ├── user.py
 │    └── task.py
 ├── services/
 │    ├── auth_service.py
 │    └── task_service.py
 ├── routes/
 │    ├── auth.py
 │    └── task.py
 ├── core/
 │    └── security.py