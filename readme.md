# 🏦 PyBank – Bank Account System (OOP + Tkinter UI)

## 🚀 Overview

This project is a **Bank Account System built using Object-Oriented Programming (OOP) in Python**, extended with a **desktop graphical user interface (GUI)** using Tkinter.

Here’s a more polished, **highlighted and visually strong version** for your README:

---

## 🔹 Detailed Description

Developed a **modular Bank Account Management System** using Python, applying core **Object-Oriented Programming (OOP)** principles such as **inheritance, encapsulation, and polymorphism** to design a clean and scalable architecture. The system supports **Savings and Current account types**, along with **secure PIN-based authentication**, **transaction tracking**, and **fund transfer operations**.

Built an interactive desktop interface using Tkinter, enabling users to perform key banking operations such as **deposit**, **withdrawal**, and **balance inquiry** in a user-friendly environment. The UI is designed as a **lightweight presentation layer** that directly interacts with the underlying business logic, ensuring no duplication of core functionality.

The project emphasizes **separation of concerns**, where:

* The **backend layer** handles all business rules and validations
* The **UI layer** focuses purely on user interaction and event handling

This design closely mirrors **real-world application architecture**, where frontend and backend systems are decoupled, making the application easier to maintain, extend, and scale.

# ══════════════════════════════════════════════════════════════════════════════════════════


## 🧩 Project Structure
```bash
bank.py   → Core OOP business logic
ui.py     → Tkinter GUI layer
```

# ══════════════════════════════════════════════════════════════════════════════════════════


## ⚙️ Prerequisites

### Fix Terminal Encoding (Important for Windows)

To properly display Unicode characters (₹, ✔, ═, etc.), run:

```bash
chcp 65001
```
Then execute your program:
```bash
python bank.py
```

👉 This enables **UTF-8 encoding support** in your terminal.

# ══════════════════════════════════════════════════════════════════════════════════════════

## 📦 What is Tkinter?

Tkinter is the **built-in GUI library in Python** used to create desktop applications.

### It allows you to create:

* Windows
* Buttons
* Forms
* Input fields

👉 No browser is required — everything runs as a native desktop app.

---

## 🧠 Conceptual Understanding

### Web vs Tkinter Mapping

| Web Development              | Tkinter (Python)               |
| ---------------------------- | ------------------------------ |
| `<button onClick={deposit}>` | `Button(..., command=deposit)` |
| HTML                         | Tkinter Widgets                |
| CSS                          | Basic Styling (limited)        |
| Event Listeners              | Command Callbacks              |

👉 Core idea:

* UI element → triggers function → updates data

# ══════════════════════════════════════════════════════════════════════════════════════════

### ✅ Tkinter UI (ui.py)

* Interactive desktop interface
* Input fields for amount & PIN
* Buttons for operations:

  * Deposit
  * Withdraw
  * Check balance

# ══════════════════════════════════════════════════════════════════════════════════════════
