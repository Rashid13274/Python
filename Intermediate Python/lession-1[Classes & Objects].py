# ─────────────────────────────────────────────
# INTERMEDIATE L1 — Classes & Objects
# A class is a blueprint. An object is a real
# instance made from that blueprint.
# ─────────────────────────────────────────────

class Student:
    """Docstring: describes what the class does."""

    # __init__ = constructor — runs automatically
    # when you create an object: Student(...)
    # 'self' always refers to the current object
    def __init__(self, name, age, grade):
        self.name    = name     # instance attribute
        self.age     = age
        self.grade   = grade
        self.courses = []       # fresh list per student

    # Instance method — always has 'self' first
    def introduce(self):
        print(f"Hi! I'm {self.name}, age {self.age}")

    def enroll(self, course):
        self.courses.append(course)
        print(f"{self.name} enrolled in {course}")

    def show_courses(self):
        if self.courses:
            print(f"Courses: {', '.join(self.courses)}")
        else:
            print("No courses yet.")

    # __str__ controls what print(obj) shows
    def __str__(self):
        return f"Student({self.name}, {self.age})"


# ── Creating objects ───────────────────────────
s1 = Student("Rashid", 22, "A")
s2 = Student("Ali",    20, "B")

s1.introduce()       # Hi! I'm Rashid, age 22
s1.enroll("Python")
s1.enroll("Django")
s1.show_courses()    # Courses: Python, Django
print(s1)            # Student(Rashid, 22)

# ── Class attribute — shared by ALL objects ────
class BankAccount:
    bank_name     = "PyBank"   # shared across all accounts
    interest_rate = 0.05

    def __init__(self, owner, balance=0):
        self.owner   = owner   # unique per object
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited {amount}. Balance: {self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds!")
            return
        self.balance -= amount
        print(f"Withdrawn {amount}. Balance: {self.balance}")

    def __str__(self):
        return f"{self.owner} | ₹{self.balance}"


acc = BankAccount("Rashid", 5000)
acc.deposit(2000)     # Balance: 7000
acc.withdraw(1500)    # Balance: 5500
print(acc)            # Rashid | ₹5500
print(BankAccount.bank_name)  # PyBank