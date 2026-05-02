# ═══════════════════════════════════════════════════════════════
# PROJECT 1 — Bank Account System (OOP)
#
# NODE.JS SIMILARITY:
#   Python class   ≈  JavaScript class (ES6+)
#   __init__       ≈  constructor()
#   self           ≈  this
#   @property      ≈  get balance() { } in JS
#   raise Error()  ≈  throw new Error()
#   __str__        ≈  toString() in JS
#   Inheritance    ≈  class SavingsAccount extends BankAccount
#
# RUN: python bank.py
# ═══════════════════════════════════════════════════════════════

from datetime import datetime
from typing import Optional


# ── Custom Exceptions (like custom Error classes in Node.js) ───
# In Node.js: class InsufficientFundsError extends Error {}
class InsufficientFundsError(Exception):
    def __init__(self, amount: float, balance: float):
        super().__init__(f"Cannot withdraw ₹{amount:.2f}. Balance: ₹{balance:.2f}")
        self.amount  = amount
        self.balance = balance

class AccountLockedError(Exception):
    pass

class InvalidAmountError(Exception):
    pass


# ── Transaction model (like a TypeScript interface/DTO in Nest) ─
class Transaction:
    """
    In NestJS you'd have a @Entity() or DTO class.
    Here we use a plain Python class as a data container.
    """
    def __init__(self, txn_type: str, amount: float, note: str = ""):
        self.type      = txn_type                        # 'deposit' | 'withdrawal' | 'transfer'
        self.amount    = amount
        self.note      = note
        self.timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def __str__(self) -> str:
        # __str__ ≈ toString() in JavaScript
        symbol = "+" if self.type == "deposit" else "-"
        return f"[{self.timestamp}] {self.type.upper():12} {symbol}₹{self.amount:>10.2f}  {self.note}"


# ── Base class — like an abstract base in TypeScript ──────────
class BankAccount:
    """
    Base account class.
    JS equivalent:
        class BankAccount {
            #balance;          ← private field
            constructor(owner, balance) { ... }
        }
    """
    # Class attribute (static in JS): shared across ALL instances
    BANK_NAME     = "PyBank"
    MAX_FAIL_PINS = 3

    def __init__(self, owner: str, account_no: str, initial_deposit: float = 0.0):
        # Instance attributes — same as setting this.x in JS constructor
        self.owner       = owner
        self.account_no  = account_no
        self._balance    = initial_deposit    # _ prefix = "private" by convention
        self._locked     = False
        self._fail_count = 0
        self._pin: Optional[str] = None
        self._transactions: list[Transaction] = []

        # Record the opening deposit
        if initial_deposit > 0:
            self._transactions.append(
                Transaction("deposit", initial_deposit, "Account opening")
            )

    # ── @property (getter) — like get balance() {} in JS ──────
    @property
    def balance(self) -> float:
        return self._balance

    @property
    def is_locked(self) -> bool:
        return self._locked

    # ── Methods ────────────────────────────────────────────────
    def set_pin(self, pin: str) -> None:
        if len(pin) != 4 or not pin.isdigit():
            raise ValueError("PIN must be exactly 4 digits")
        self._pin = pin
        print(f"  PIN set successfully for account {self.account_no}")

    def _verify_pin(self, pin: str) -> bool:
        """
        Private helper — underscore prefix signals internal use.
        In NestJS you'd mark this as private verify_pin(): boolean
        """
        if self._locked:
            raise AccountLockedError("Account is locked. Contact support.")
        if self._pin and pin != self._pin:
            self._fail_count += 1
            if self._fail_count >= self.MAX_FAIL_PINS:
                self._locked = True
                raise AccountLockedError("Too many wrong PINs. Account locked.")
            remaining = self.MAX_FAIL_PINS - self._fail_count
            raise ValueError(f"Wrong PIN. {remaining} attempt(s) remaining.")
        self._fail_count = 0   # reset on success
        return True

    def _validate_amount(self, amount: float) -> None:
        """Reusable guard — like a NestJS ValidationPipe."""
        if not isinstance(amount, (int, float)):
            raise InvalidAmountError("Amount must be a number")
        if amount <= 0:
            raise InvalidAmountError("Amount must be greater than zero")

    def deposit(self, amount: float, note: str = "") -> float:
        self._validate_amount(amount)
        self._balance += amount
        self._transactions.append(Transaction("deposit", amount, note))
        print(f"  ✔ Deposited ₹{amount:.2f}. New balance: ₹{self._balance:.2f}")
        return self._balance

    def withdraw(self, amount: float, pin: str = "", note: str = "") -> float:
        self._validate_amount(amount)
        if self._pin:
            self._verify_pin(pin)      # PIN required if one is set
        if amount > self._balance:
            raise InsufficientFundsError(amount, self._balance)
        self._balance -= amount
        self._transactions.append(Transaction("withdrawal", amount, note))
        print(f"  ✔ Withdrew ₹{amount:.2f}. New balance: ₹{self._balance:.2f}")
        return self._balance

    def transfer(self, target: "BankAccount", amount: float, pin: str = "") -> None:
        """
        Transfer money to another account.
        Type hint "BankAccount" in quotes = forward reference
        (the class is referencing itself before it's fully defined)
        """
        print(f"\n  Transferring ₹{amount:.2f} → {target.owner}...")
        self.withdraw(amount, pin, note=f"Transfer to {target.account_no}")
        target.deposit(amount, note=f"Transfer from {self.account_no}")

    def get_statement(self) -> None:
        """Print all transactions — like a GET /account/:id/statement endpoint."""
        print(f"\n{'═'*60}")
        print(f"  {self.BANK_NAME} — Account Statement")
        print(f"  Owner:   {self.owner}")
        print(f"  Account: {self.account_no}")
        print(f"  Type:    {self.__class__.__name__}")   # shows subclass name too
        print(f"{'─'*60}")
        if not self._transactions:
            print("  No transactions yet.")
        for txn in self._transactions:
            print(f"  {txn}")
        print(f"{'─'*60}")
        print(f"  Current Balance: ₹{self._balance:.2f}")
        print(f"{'═'*60}\n")

    def __str__(self) -> str:
        # Like toString() in JS — what print(account) shows
        status = "🔒 LOCKED" if self._locked else "✔ Active"
        return f"[{self.__class__.__name__}] {self.owner} | A/C {self.account_no} | ₹{self._balance:.2f} | {status}"


# ── Inheritance — class SavingsAccount extends BankAccount ─────
class SavingsAccount(BankAccount):
    """
    Inherits ALL methods from BankAccount.
    Adds: interest rate, minimum balance enforcement.

    JS equivalent:
        class SavingsAccount extends BankAccount {
            constructor(...args) { super(...args); this.rate = rate; }
        }
    """
    DEFAULT_RATE = 0.04     # 4% per annum

    def __init__(self, owner: str, account_no: str,
                 initial_deposit: float = 0.0, interest_rate: float = DEFAULT_RATE):
        super().__init__(owner, account_no, initial_deposit)  # super() ≈ super() in JS
        self.interest_rate  = interest_rate
        self.MIN_BALANCE    = 1000.0

    def withdraw(self, amount: float, pin: str = "", note: str = "") -> float:
        """Override withdraw to enforce minimum balance."""
        if (self._balance - amount) < self.MIN_BALANCE:
            raise InsufficientFundsError(
                amount, self._balance - self.MIN_BALANCE  # available amount
            )
        return super().withdraw(amount, pin, note)    # call parent's withdraw

    def apply_interest(self) -> float:
        """Add annual interest to balance."""
        interest = round(self._balance * self.interest_rate, 2)
        self.deposit(interest, note=f"Interest @ {self.interest_rate*100}%")
        print(f"  Interest applied: ₹{interest:.2f}")
        return interest


class CurrentAccount(BankAccount):
    """Business account with overdraft facility."""

    def __init__(self, owner: str, account_no: str,
                 initial_deposit: float = 0.0, overdraft_limit: float = 10000.0):
        super().__init__(owner, account_no, initial_deposit)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount: float, pin: str = "", note: str = "") -> float:
        """Allow withdrawal into overdraft up to the limit."""
        self._validate_amount(amount)
        if self._pin:
            self._verify_pin(pin)
        available = self._balance + self.overdraft_limit
        if amount > available:
            raise InsufficientFundsError(amount, available)
        self._balance -= amount
        self._transactions.append(Transaction("withdrawal", amount, note or "Overdraft"))
        print(f"  ✔ Withdrew ₹{amount:.2f}. Balance: ₹{self._balance:.2f}")
        return self._balance


# ── Polymorphism demo — like using an interface type in TS ─────
def print_account_summary(accounts: list[BankAccount]) -> None:
    """
    Works for ANY account type — BankAccount, Savings, Current.
    TS equivalent: function summary(accounts: BankAccount[]): void
    """
    print("\n── All Accounts Summary ──")
    for acc in accounts:
        print(f"  {acc}")    # calls __str__ on each (polymorphism)


# ═══════════════════════════════════════════════════════════════
# DEMO / MAIN — like index.js in Node.js
# ═══════════════════════════════════════════════════════════════
if __name__ == "__main__":
    print("═" * 60)
    print("  PyBank — Account System Demo")
    print("═" * 60)

    # Create accounts
    savings = SavingsAccount("Rashid Khan", "SAV-001", initial_deposit=5000.0)
    current = CurrentAccount("Rashid's Business", "CUR-001", initial_deposit=10000.0)
    friend  = SavingsAccount("Ali Ahmed", "SAV-002", initial_deposit=2000.0)

    savings.set_pin("1234")

    print("\n── Savings Account Operations ──")
    savings.deposit(3000, note="Salary credit")
    savings.withdraw(1500, pin="1234", note="Grocery shopping")
    savings.apply_interest()

    print("\n── Current Account Operations ──")
    current.deposit(5000, note="Client payment")
    current.withdraw(12000, note="Equipment purchase")  # uses overdraft

    print("\n── Transfer ──")
    savings.transfer(friend, 1000, pin="1234")

    # Wrong PIN demo
    print("\n── Wrong PIN demo ──")
    try:
        savings.withdraw(100, pin="9999", note="test")
    except ValueError as e:
        print(f"  ✘ {e}")

    # Statements
    savings.get_statement()
    current.get_statement()

    # Polymorphism
    print_account_summary([savings, current, friend])