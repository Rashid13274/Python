import tkinter as tk
from tkinter import messagebox
from bank import SavingsAccount, CurrentAccount

# ── Create accounts (using your existing logic) ──
savings = SavingsAccount("Rashid Khan", "SAV-001", initial_deposit=5000.0)
savings.set_pin("1234")

# ── UI Functions (connect UI → backend) ──
def deposit():
    try:
        amount = float(amount_entry.get())
        savings.deposit(amount)
        update_balance()
        messagebox.showinfo("Success", f"Deposited ₹{amount}")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def withdraw():
    try:
        amount = float(amount_entry.get())
        pin = pin_entry.get()
        savings.withdraw(amount, pin)
        update_balance()
        messagebox.showinfo("Success", f"Withdrew ₹{amount}")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def show_balance():
    messagebox.showinfo("Balance", f"₹{savings.balance:.2f}")

def update_balance():
    balance_label.config(text=f"Balance: ₹{savings.balance:.2f}")

# ── UI Setup ──
root = tk.Tk()
root.title("PyBank Desktop App")
root.geometry("350x300")

tk.Label(root, text="PyBank System", font=("Arial", 16)).pack(pady=10)

# Amount input
tk.Label(root, text="Enter Amount").pack()
amount_entry = tk.Entry(root)
amount_entry.pack()

# PIN input
tk.Label(root, text="Enter PIN").pack()
pin_entry = tk.Entry(root, show="*")
pin_entry.pack()

# Buttons
tk.Button(root, text="Deposit", command=deposit).pack(pady=5)
tk.Button(root, text="Withdraw", command=withdraw).pack(pady=5)
tk.Button(root, text="Check Balance", command=show_balance).pack(pady=5)

# Balance label
balance_label = tk.Label(root, text="Balance: ₹0.00", font=("Arial", 12))
balance_label.pack(pady=10)

update_balance()

# Run app (event loop)
root.mainloop()