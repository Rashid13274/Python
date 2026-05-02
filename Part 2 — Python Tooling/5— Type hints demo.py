# type_hints_demo.py
# ─────────────────────────────────────────────────────────────
# Type hints = tell Python (and tools) what TYPE a variable is.
# Python does NOT enforce them at runtime — they're for:
#   1. Editors (VS Code IntelliSense / autocomplete)
#   2. mypy (static type checker — finds bugs before you run code)
#   3. FastAPI (uses them for automatic request validation!)
#
# Install mypy: pip install mypy
# Run:          mypy type_hints_demo.py
# ─────────────────────────────────────────────────────────────

from typing import Optional, Union


# ── Without type hints ────────────────────────────────────────
def add(a, b):
    return a + b

add(1, 2)       # fine
add("a", "b")   # also fine — Python allows both, but is it intended?


# ── With type hints ───────────────────────────────────────────
def add_typed(a: int, b: int) -> int:
    """
    a: int  → parameter 'a' must be int
    b: int  → parameter 'b' must be int
    -> int  → function returns an int
    """
    return a + b

add_typed(1, 2)        # mypy: OK
# add_typed("a", "b")  # mypy: ERROR — Argument 1 has incompatible type "str"


# ── Basic type annotations ────────────────────────────────────
name:    str   = "Rashid"
age:     int   = 22
score:   float = 95.5
active:  bool  = True


# ── Collections ───────────────────────────────────────────────
# Python 3.9+: use list[], dict[], tuple[] directly (lowercase)
# Python 3.8 and below: from typing import List, Dict, Tuple

def get_names() -> list[str]:
    return ["Rashid", "Ali", "Sara"]

def get_scores() -> dict[str, int]:
    return {"Rashid": 95, "Ali": 88}

def process_coords(point: tuple[float, float]) -> float:
    x, y = point
    return (x ** 2 + y ** 2) ** 0.5


# ── Optional — value can be None ──────────────────────────────
# Optional[str] is shorthand for Union[str, None]
def find_student(student_id: int) -> Optional[dict]:
    """
    Returns a student dict if found, or None if not found.
    Without Optional, mypy would expect this to always return dict.
    """
    db = {1: {"name": "Rashid"}, 2: {"name": "Ali"}}
    return db.get(student_id)   # .get() returns None if key missing

student = find_student(1)

# mypy knows student could be None — forces you to handle it
if student is not None:
    print(student["name"])      # mypy: OK — we checked for None
# print(student["name"])        # mypy: ERROR — student might be None


# ── Union — one of several types ──────────────────────────────
# Python 3.10+: use X | Y syntax
def parse_id(value: str | int) -> int:
    """Accepts either a string '42' or an integer 42."""
    return int(value)

# Python 3.9 and below:
def parse_id_old(value: Union[str, int]) -> int:
    return int(value)


# ── Typed classes ─────────────────────────────────────────────
class Student:
    name:   str
    age:    int
    email:  str
    course: Optional[str]    # course might not be assigned yet

    def __init__(self, name: str, age: int, email: str) -> None:
        # -> None because __init__ never returns a value
        self.name   = name
        self.age    = age
        self.email  = email
        self.course = None

    def enroll(self, course: str) -> None:
        self.course = course

    def get_info(self) -> dict[str, str | int]:
        return {"name": self.name, "age": self.age}


s = Student("Rashid", 22, "rashid@example.com")
s.enroll("Python")
info = s.get_info()


# ── dataclass — cleaner typed class ───────────────────────────
from dataclasses import dataclass, field

@dataclass
class Product:
    """
    @dataclass auto-generates __init__, __str__, __repr__
    based on the type-annotated fields.
    All fields need type annotations.
    """
    id:       int
    name:     str
    price:    float
    in_stock: bool = True              # default value
    tags:     list[str] = field(default_factory=list)  # mutable default

p = Product(id=1, name="Python Book", price=499.0)
print(p)        # Product(id=1, name='Python Book', price=499.0, in_stock=True, tags=[])
p.tags.append("education")


# ── mypy — what it catches ────────────────────────────────────
def calculate_discount(price: float, pct: float) -> float:
    return price * (1 - pct / 100)

total: str = calculate_discount(1000.0, 10)
# mypy ERROR: Incompatible types in assignment
# (expression has type "float", variable has type "str")
# This would be a silent runtime bug without mypy!


# ── Type aliases — name complex types ─────────────────────────
StudentRecord = dict[str, str | int | list]
Database      = list[StudentRecord]

def get_all(db: Database) -> list[str]:
    return [str(s["name"]) for s in db]


# ── Callable type hint ─────────────────────────────────────────
from typing import Callable

def apply(func: Callable[[int, int], int], a: int, b: int) -> int:
    """
    Callable[[arg_types], return_type]
    This means: func is a function that takes (int, int) and returns int
    """
    return func(a, b)

apply(add_typed, 3, 4)      # mypy: OK
apply(str, 3, 4)            # mypy: ERROR — str doesn't match signature