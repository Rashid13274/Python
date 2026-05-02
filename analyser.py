# ═══════════════════════════════════════════════════════════════
# PROJECT 2 — CSV Data Analyser
#
# NODE.JS SIMILARITY:
#   csv module (Python)    ≈  csv-parser / fast-csv (npm)
#   list of dicts          ≈  array of objects in JS
#   dict comprehension     ≈  array.reduce() in JS
#   sorted(..., key=)      ≈  array.sort((a,b) => ...) in JS
#   filter(fn, list)       ≈  array.filter(fn) in JS
#   [x for x in list]      ≈  array.map(fn) in JS
#   open() + context mgr   ≈  fs.createReadStream() in Node
#
# RUN: python analyser.py
# ═══════════════════════════════════════════════════════════════

import csv
import os
from collections import defaultdict
from typing import Any


# ── Helper: print a section header ────────────────────────────
def header(title: str) -> None:
    print(f"\n{'═'*55}")
    print(f"  {title}")
    print(f"{'═'*55}")


# ═══════════════════════════════════════════════════════════════
# DATA LOADING — like reading from a DB or JSON API in Node.js
# ═══════════════════════════════════════════════════════════════

def load_csv(filepath: str) -> list[dict]:
    """
    Read CSV → list of dicts.
    Each row becomes a dict where keys = column headers.

    Node.js equivalent with csv-parser:
        const rows = [];
        fs.createReadStream('file.csv')
          .pipe(csv())
          .on('data', row => rows.push(row))
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"CSV not found: {filepath}")

    rows = []
    with open(filepath, newline="", encoding="utf-8") as f:
        # DictReader makes each row a dict — column name is the key
        reader = csv.DictReader(f)
        for row in reader:
            # CSV reads everything as strings — cast numeric fields
            # Like parseInt() / parseFloat() in JavaScript
            row["quantity"]   = int(row["quantity"])
            row["unit_price"] = float(row["unit_price"])
            row["revenue"]    = row["quantity"] * row["unit_price"]  # computed column
            rows.append(row)

    print(f"  ✔ Loaded {len(rows)} rows from '{filepath}'")
    return rows


# ═══════════════════════════════════════════════════════════════
# ANALYSIS FUNCTIONS — pure data transformation
# Each function = one "query" (like a SQL SELECT or Mongo aggregate)
# ═══════════════════════════════════════════════════════════════

def total_revenue(data: list[dict]) -> float:
    """
    Sum all revenue values.
    JS: data.reduce((sum, row) => sum + row.revenue, 0)
    Python: sum(iterable) with a generator expression
    """
    return sum(row["revenue"] for row in data)


def revenue_by_group(data: list[dict], group_key: str) -> dict[str, float]:
    """
    Group rows by a column and sum their revenue.
    Like SQL: SELECT group_key, SUM(revenue) GROUP BY group_key
    JS equivalent: data.reduce((acc, row) => {
        acc[row[key]] = (acc[row[key]] || 0) + row.revenue; return acc;
    }, {})

    defaultdict(float) auto-initialises missing keys to 0.0
    so we never need to check 'if key not in dict' before adding.
    """
    grouped: dict[str, float] = defaultdict(float)
    for row in data:
        grouped[row[group_key]] += row["revenue"]
    # Sort by revenue descending — like .sort((a,b) => b.rev - a.rev) in JS
    return dict(sorted(grouped.items(), key=lambda x: x[1], reverse=True))


def top_n(data: dict[str, float], n: int = 5) -> dict[str, float]:
    """Return top N entries from an already-sorted dict."""
    return dict(list(data.items())[:n])


def filter_by(data: list[dict], key: str, value: Any) -> list[dict]:
    """
    Filter rows where key == value.
    JS: data.filter(row => row[key] === value)
    Python list comprehension is the idiomatic equivalent.
    """
    return [row for row in data if row[key] == value]


def monthly_revenue(data: list[dict]) -> dict[str, float]:
    """
    Group revenue by month (YYYY-MM) from the date column.
    date format: '2024-01-05' → slice first 7 chars → '2024-01'

    JS: row.date.slice(0, 7)  ≈  Python: row['date'][:7]
    """
    monthly: dict[str, float] = defaultdict(float)
    for row in data:
        month = row["date"][:7]     # '2024-01-05' → '2024-01'
        monthly[month] += row["revenue"]
    return dict(sorted(monthly.items()))   # sort by date ascending


def stats(values: list[float]) -> dict[str, float]:
    """
    Basic statistics for a list of numbers.
    No numpy needed — pure Python.
    """
    if not values:
        return {}
    n      = len(values)
    total  = sum(values)
    mean   = total / n
    sorted_vals = sorted(values)
    mid    = n // 2
    median = sorted_vals[mid] if n % 2 != 0 else (sorted_vals[mid-1] + sorted_vals[mid]) / 2
    return {
        "count":  n,
        "total":  total,
        "mean":   round(mean, 2),
        "median": median,
        "min":    min(values),
        "max":    max(values),
    }


def salesperson_leaderboard(data: list[dict]) -> list[dict]:
    """
    Build a ranked leaderboard of salespeople.
    Like an aggregation pipeline in MongoDB / GROUP BY in SQL.
    """
    board: dict[str, dict] = defaultdict(lambda: {"orders": 0, "revenue": 0.0, "units": 0})

    for row in data:
        sp = row["salesperson"]
        board[sp]["orders"]  += 1
        board[sp]["revenue"] += row["revenue"]
        board[sp]["units"]   += row["quantity"]

    # Convert to list of dicts + add rank
    ranked = sorted(board.items(), key=lambda x: x[1]["revenue"], reverse=True)
    return [
        {"rank": i+1, "name": name, **metrics}
        for i, (name, metrics) in enumerate(ranked)
    ]


# ═══════════════════════════════════════════════════════════════
# REPORT PRINTING — like a controller formatting API responses
# ═══════════════════════════════════════════════════════════════

def print_dict_table(data: dict, label_col: str = "Name", val_col: str = "Revenue (₹)"):
    """Print a dict as a formatted two-column table."""
    print(f"  {'#':<4} {label_col:<20} {val_col:>14}")
    print(f"  {'─'*42}")
    for i, (k, v) in enumerate(data.items(), 1):
        print(f"  {i:<4} {k:<20} {v:>14,.2f}")


def print_leaderboard(board: list[dict]):
    print(f"  {'#':<4} {'Name':<12} {'Orders':>7} {'Units':>7} {'Revenue (₹)':>14}")
    print(f"  {'─'*48}")
    for row in board:
        print(f"  {row['rank']:<4} {row['name']:<12} {row['orders']:>7} {row['units']:>7} {row['revenue']:>14,.2f}")


def save_report(data: list[dict], output_path: str) -> None:
    """
    Write analysis results back to a new CSV.
    Like writing to a file with fs.writeFileSync() in Node.
    """
    if not data:
        return
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)
    print(f"\n  ✔ Report saved → {output_path}")


# ═══════════════════════════════════════════════════════════════
# MAIN — wire everything together (like app.js in Node)
# ═══════════════════════════════════════════════════════════════
if __name__ == "__main__":
    # Resolve path relative to this file — like __dirname in Node.js
    # __file__ = current file's path, os.path.dirname = its folder
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    CSV_PATH = os.path.join(BASE_DIR, "sales_data.csv")

    print("═" * 55)
    print("  CSV Sales Data Analyser")
    print("═" * 55)

    # 1. Load data
    data = load_csv(CSV_PATH)

    # 2. Overall stats
    header("OVERVIEW")
    revenues = [row["revenue"] for row in data]
    s = stats(revenues)
    print(f"  Total Revenue : ₹{s['total']:>12,.2f}")
    print(f"  Orders        : {s['count']:>12}")
    print(f"  Avg Order     : ₹{s['mean']:>12,.2f}")
    print(f"  Median Order  : ₹{s['median']:>12,.2f}")
    print(f"  Highest Order : ₹{s['max']:>12,.2f}")
    print(f"  Lowest Order  : ₹{s['min']:>12,.2f}")

    # 3. Revenue by category
    header("REVENUE BY CATEGORY")
    by_category = revenue_by_group(data, "category")
    print_dict_table(by_category, "Category")

    # 4. Revenue by product (top 5)
    header("TOP 5 PRODUCTS BY REVENUE")
    by_product = top_n(revenue_by_group(data, "product"), 5)
    print_dict_table(by_product, "Product")

    # 5. Revenue by region
    header("REVENUE BY REGION")
    by_region = revenue_by_group(data, "region")
    print_dict_table(by_region, "Region")

    # 6. Monthly trend
    header("MONTHLY REVENUE TREND")
    monthly = monthly_revenue(data)
    peak_month = max(monthly, key=monthly.get)
    for month, rev in monthly.items():
        bar = "█" * int(rev / 20000)
        peak_flag = " ← PEAK" if month == peak_month else ""
        print(f"  {month}  {bar:<20} ₹{rev:>10,.0f}{peak_flag}")

    # 7. Salesperson leaderboard
    header("SALESPERSON LEADERBOARD")
    board = salesperson_leaderboard(data)
    print_leaderboard(board)

    # 8. Filter example — Electronics only
    header("ELECTRONICS ORDERS ONLY")
    electronics = filter_by(data, "category", "Electronics")
    elec_rev = total_revenue(electronics)
    print(f"  {len(electronics)} orders | Total: ₹{elec_rev:,.2f}")

    # 9. Save leaderboard to CSV
    report_path = os.path.join(BASE_DIR, "leaderboard_report.csv")
    save_report(board, report_path)

    print(f"\n  Done! Analysed {len(data)} records.\n")