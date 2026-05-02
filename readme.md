# 📊 CSV Sales Data Analyser (Python OOP)


## 🚀 Overview

This project is a **CSV-based Sales Data Analysis Tool** built using Python. It reads structured data from a CSV file, processes it using **Object-Oriented and functional programming concepts**, and generates meaningful business insights such as revenue trends, top products, and salesperson performance.

### 🔹 Detailed Description
Developed a data analysis system using Python to process CSV-based sales data, implementing aggregation, filtering, and statistical analysis. The application reads structured data, transforms it into usable formats, and generates business insights including revenue breakdowns, monthly trends, and ranked leaderboards. The design follows a modular approach, separating data loading, processing, and reporting logic, similar to real-world backend analytics systems.

---

## 🧠 Key Concepts Used

* Data Processing with `csv` module
* List of dictionaries (similar to JSON objects)
* Aggregation & grouping (like SQL `GROUP BY`)
* Sorting, filtering, and transformations
* Clean modular function design

# ═══════════════════════════════════════════════════════════════════════════════════


## 📂 Project Structure

```bash
PROJECT 2 — CSV Data Analyser (OOP)
│
├── analyser.py        # Main script (data loading + analysis)
├── sales_data.csv     # Input dataset
├── leaderboard_report.csv  # Output report (generated)
```

# ═══════════════════════════════════════════════════════════════════════════════════


## ⚙️ How It Works
```bash
CSV File → Load Data → Transform → Analyze → Print Reports → Save Output
```

## 📥 Input Data (CSV)
The system reads from: ```sales_data.csv```

### Expected Columns:

* `order_id`
* `date` (YYYY-MM-DD)
* `product`
* `category`
* `quantity`
* `unit_price`
* `region`
* `salesperson`

👉 A computed field `revenue = quantity × unit_price` is generated during processing.

# ═══════════════════════════════════════════════════════════════════════════════════

## ▶️ How to Run

### 1. Place CSV file in project folder

```sales_data.csv```

### 2. Run the script

```bash id="j0s2uq"
python analyser.py
```
# ═══════════════════════════════════════════════════════════════════════════════════

## 📊 Features

### 🔹 Data Loading

* Reads CSV into list of dictionaries
* Converts numeric fields (int/float)
* Adds computed `revenue` column


### 🔹 Overview Statistics

* Total revenue
* Number of orders
* Average & median order value
* Highest & lowest order


### 🔹 Revenue Analysis

* Revenue by **category**
* Revenue by **product (Top N)**
* Revenue by **region**


### 🔹 Monthly Trends

* Groups revenue by month
* Displays visual bar representation in terminal


### 🔹 Salesperson Leaderboard

* Ranks salespeople based on:

  * Total revenue
  * Number of orders
  * Units sold


### 🔹 Filtering

* Filter dataset by any field (e.g., category = Electronics)


### 🔹 Report Export

* Saves leaderboard into:

```leaderboard_report.csv```
# ═══════════════════════════════════════════════════════════════════════════════════


## 🧠 Node.js vs Python Mapping

| Node.js Concept       | Python Equivalent          |
| --------------------- | -------------------------- |
| csv-parser / fast-csv | `csv.DictReader`           |
| Array of objects      | List of dictionaries       |
| `.map()`              | List comprehension         |
| `.filter()`           | List comprehension         |
| `.reduce()`           | `sum()` / dict aggregation |
| fs.readFile           | `open()`                   |

# ═══════════════════════════════════════════════════════════════════════════════════


## 🏗️ Architecture

```bash
Data Source (CSV)
        ↓
load_csv()
        ↓
Analysis Functions
        ↓
Formatted Console Output
        ↓
CSV Report Export
```
# ═══════════════════════════════════════════════════════════════════════════════════

