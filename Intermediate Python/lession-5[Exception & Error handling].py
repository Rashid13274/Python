# ─────────────────────────────────────────────
# INTERMEDIATE L5 — Exception Handling
# try   → attempt this code
# except → if error occurs, run this instead
# else  → runs ONLY if no error occurred
# finally → ALWAYS runs (cleanup goes here)
# ─────────────────────────────────────────────

# ── Basic try/except ──────────────────────────
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")   # no crash

# ── Multiple exceptions ────────────────────────
def safe_divide(a, b):
    try:
        return a / b
    except TypeError:
        print("Arguments must be numbers"); return None
    except ZeroDivisionError:
        print("Cannot divide by zero");     return None

# ── else + finally ────────────────────────────
def read_file(filename):
    try:
        f = open(filename)
        data = f.read()
        f.close()
    except FileNotFoundError:
        print(f"'{filename}' not found!"); return None
    else:
        print(f"Read {len(data)} chars.")  # only on success
        return data
    finally:
        print("Done.")          # ALWAYS runs — perfect for cleanup

read_file("user.json")          # success path
read_file("ghost.txt")          # error path

# ── Capturing the error message ───────────────
try:
    [1,2,3][99]
except IndexError as e:
    print(f"Caught: {e}")       # list index out of range

# ── Raising exceptions ─────────────────────────
def set_age(age):
    if not isinstance(age, int):
        raise TypeError("Age must be an integer")
    if not (0 <= age <= 150):
        raise ValueError(f"Age {age} is unrealistic")
    return age

# ── Custom exception class ────────────────────
class InsufficientFundsError(Exception):
    def __init__(self, amount, balance):
        super().__init__(f"Cannot withdraw {amount}. Balance: {balance}")

class BankAccount:
    def __init__(self, balance): self.balance = balance
    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError(amount, self.balance)
        self.balance -= amount

acc = BankAccount(1000)
try:
    acc.withdraw(5000)
except InsufficientFundsError as e:
    print(e)    # Cannot withdraw 5000. Balance: 1000