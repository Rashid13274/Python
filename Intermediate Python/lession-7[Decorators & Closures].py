# ─────────────────────────────────────────────
# INTERMEDIATE L7 — Decorators & Closures
# Closure = inner function that remembers outer scope
# Decorator = function that wraps another function
# @decorator is just shorthand for: f = decorator(f)
# ─────────────────────────────────────────────

# ── Closure ───────────────────────────────────
def make_multiplier(factor):
    def inner(number):
        return number * factor   # 'factor' remembered from outer
    return inner                 # return the function object

double = make_multiplier(2)
triple = make_multiplier(3)
print(double(5))    # 10
print(triple(5))    # 15


# ── Decorator — the manual way ─────────────────
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print(f"Before {func.__name__}()")
        result = func(*args, **kwargs)   # call original
        print(f"After {func.__name__}()")
        return result
    return wrapper

# @my_decorator is identical to: say_hi = my_decorator(say_hi)
@my_decorator
def say_hi(name):
    print(f"Hello, {name}!")

say_hi("Rashid")


# ── Real decorator 1: TIMER ───────────────────
import time

def timer(func):
    def wrapper(*args, **kwargs):
        start  = time.perf_counter()
        result = func(*args, **kwargs)
        end    = time.perf_counter()
        print(f"[timer] {func.__name__}: {end-start:.4f}s")
        return result
    return wrapper

@timer
def heavy_work(n):
    return sum(range(n))

heavy_work(5_000_000)


# ── Real decorator 2: LOGGER ──────────────────
def logger(func):
    def wrapper(*args, **kwargs):
        print(f"[LOG] {func.__name__} called with {args}")
        result = func(*args, **kwargs)
        print(f"[LOG] returned: {result}")
        return result
    return wrapper

@logger
def multiply(a, b):
    return a * b

multiply(4, 5)


# ── Real decorator 3: ACCESS CONTROL ──────────
def login_required(func):
    def wrapper(*args, **kwargs):
        is_auth = True    # check session/JWT in real app
        if not is_auth:
            print("Access denied!")
            return None
        return func(*args, **kwargs)
    return wrapper

@login_required
def view_dashboard(user):
    print(f"Dashboard for {user}")

view_dashboard("Rashid")


# ── Stacking decorators ────────────────────────
@timer
@logger                   # applied bottom-up
def power(base, exp):
    return base ** exp

power(2, 10)


# ── Decorator with arguments ───────────────────
def repeat(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(times):
                func(*args, **kwargs)
        return wrapper
    return decorator

@repeat(3)
def greet(name):
    print(f"Hello, {name}!")

greet("Rashid")     # prints 3 times