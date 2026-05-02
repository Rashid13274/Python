# ═══════════════════════════════════════════════════════════════
# PROJECT 1 — Calculator
#
# NODE.JS SIMILARITY:
#   input()            ≈  prompt-sync / readline in Node.js
#   while True loop    ≈  while(true) in JS
#   def function()     ≈  function myFunc() {} in JS
#   match/case         ≈  switch/case in JS  (Python 3.10+)
#   f"string {var}"    ≈  `string ${var}`  (template literals)
#   try/except         ≈  try/catch in JS
#   None               ≈  null in JS
#
# RUN: python calculator.py
# ═══════════════════════════════════════════════════════════════

import math   # built-in module — like importing a Node built-in


# ─────────────────────────────────────────────────────────────
# PURE MATH FUNCTIONS
# Each function does ONE thing — single responsibility principle.
# Same idea as utility functions in a Node.js utils.js file.
# ─────────────────────────────────────────────────────────────

def add(a: float, b: float) -> float:
    return a + b

def subtract(a: float, b: float) -> float:
    return a - b

def multiply(a: float, b: float) -> float:
    return a * b

def divide(a: float, b: float) -> float:
    """Division with zero-guard — raises error instead of crashing."""
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b

def power(a: float, b: float) -> float:
    """a raised to the power of b  →  a ** b  ≈  Math.pow(a, b) in JS"""
    return a ** b

def modulo(a: float, b: float) -> float:
    """Remainder after division  →  a % b  same in JS too"""
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a % b

def square_root(a: float) -> float:
    """√a  — single-operand operation"""
    if a < 0:
        raise ValueError("Cannot take square root of a negative number")
    return math.sqrt(a)

def percentage(a: float, b: float) -> float:
    """What is a% of b?  →  (a / 100) * b"""
    return (a / 100) * b


# ─────────────────────────────────────────────────────────────
# INPUT HELPERS — reusable input readers with validation
# Like helper middleware in Express (validate before processing)
# ─────────────────────────────────────────────────────────────

def get_number(prompt: str) -> float:
    """
    Keep asking until the user types a valid number.
    
    Node.js equivalent with readline:
        rl.question(prompt, (answer) => {
            const num = parseFloat(answer);
            if (isNaN(num)) { ... retry ... }
        })
    """
    while True:
        raw = input(prompt).strip()   # .strip() removes accidental whitespace
        try:
            return float(raw)         # float() ≈ parseFloat() in JS
        except ValueError:
            # ValueError is raised when float("abc") fails
            print(f"  ✘ '{raw}' is not a valid number. Try again.\n")


def get_choice(prompt: str, valid: list[str]) -> str:
    """Keep asking until user picks one of the valid options."""
    while True:
        choice = input(prompt).strip().lower()
        if choice in valid:
            return choice
        print(f"  ✘ Invalid choice. Pick one of: {', '.join(valid)}\n")


# ─────────────────────────────────────────────────────────────
# DISPLAY HELPERS
# ─────────────────────────────────────────────────────────────

def print_menu() -> None:
    """Print the operations menu."""
    print("""
┌─────────────────────────────┐
│       CALCULATOR MENU       │
├─────────────────────────────┤
│  1  Addition        (a + b) │
│  2  Subtraction     (a - b) │
│  3  Multiplication  (a × b) │
│  4  Division        (a ÷ b) │
│  5  Power           (a ^ b) │
│  6  Modulo          (a % b) │
│  7  Square Root       (√a)  │
│  8  Percentage      (a% b)  │
│  h  History                 │
│  q  Quit                    │
└─────────────────────────────┘""")


def format_result(result: float) -> str:
    """
    Format the result cleanly:
      - If it's a whole number → show as int  (5.0 → '5')
      - Otherwise → show up to 6 decimal places
    """
    if result == int(result):
        return str(int(result))
    return f"{result:.6f}".rstrip("0")   # rstrip removes trailing zeros


# ─────────────────────────────────────────────────────────────
# HISTORY — store past calculations in a list
# Like an array of objects in JavaScript: []
# ─────────────────────────────────────────────────────────────

history: list[str] = []   # module-level list, persists through the session

def save_to_history(expression: str) -> None:
    """Append a calculation string to history."""
    history.append(expression)
    if len(history) > 20:       # keep only last 20 entries
        history.pop(0)          # .pop(0) removes first item — like array.shift()

def print_history() -> None:
    if not history:
        print("\n  No history yet.\n")
        return
    print("\n── Calculation History ──")
    for i, entry in enumerate(history, 1):   # enumerate() gives index + value
        print(f"  {i:>2}. {entry}")           # :>2 = right-align in 2 chars
    print()


# ─────────────────────────────────────────────────────────────
# MAIN CALCULATOR LOOP
# The "event loop" of this app — keeps running until user quits.
# Like process.stdin in Node or readline interface loop.
# ─────────────────────────────────────────────────────────────

def run_calculator() -> None:
    """Main application loop."""
    print("\n" + "═" * 35)
    print("  Welcome to PyCalculator!")
    print("═" * 35)

    # Single-operand operations — only need one number
    single_ops = {"7", "sqrt"}

    while True:
        print_menu()
        choice = input("  Choose operation: ").strip().lower()

        # ── Quit ─────────────────────────────────────────────
        if choice in ("q", "quit", "exit"):
            print("\n  Goodbye! 👋\n")
            break

        # ── History ──────────────────────────────────────────
        if choice in ("h", "history"):
            print_history()
            continue          # skip the rest, loop back to menu

        # ── Validate choice ───────────────────────────────────
        valid_choices = {"1","2","3","4","5","6","7","8"}
        if choice not in valid_choices:
            print("  ✘ Invalid option. Please choose 1-8, h, or q.\n")
            continue

        # ── Get input numbers ─────────────────────────────────
        print()
        a = get_number("  Enter first number : ")

        # Square root only needs one number
        b = None
        if choice != "7":
            b = get_number("  Enter second number: ")

        # ── Perform calculation ───────────────────────────────
        # match/case ≈ switch/case in JavaScript (Python 3.10+)
        try:
            match choice:
                case "1":
                    result = add(a, b)
                    expr   = f"{a} + {b} = {format_result(result)}"
                case "2":
                    result = subtract(a, b)
                    expr   = f"{a} - {b} = {format_result(result)}"
                case "3":
                    result = multiply(a, b)
                    expr   = f"{a} × {b} = {format_result(result)}"
                case "4":
                    result = divide(a, b)
                    expr   = f"{a} ÷ {b} = {format_result(result)}"
                case "5":
                    result = power(a, b)
                    expr   = f"{a} ^ {b} = {format_result(result)}"
                case "6":
                    result = modulo(a, b)
                    expr   = f"{a} % {b} = {format_result(result)}"
                case "7":
                    result = square_root(a)
                    expr   = f"√{a} = {format_result(result)}"
                case "8":
                    result = percentage(a, b)
                    expr   = f"{a}% of {b} = {format_result(result)}"

            # ── Display result ────────────────────────────────
            print(f"\n  ✔ Result: {format_result(result)}")
            print(f"  ── {expr}")
            save_to_history(expr)

        except ZeroDivisionError as e:
            print(f"\n  ✘ Math Error: {e}")
        except ValueError as e:
            print(f"\n  ✘ Value Error: {e}")

        print()   # blank line before next menu


# ─────────────────────────────────────────────────────────────
# ENTRY POINT — like  if (require.main === module) {}  in Node.js
# ─────────────────────────────────────────────────────────────
if __name__ == "__main__":
    run_calculator()