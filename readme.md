# 🌐 Web Scraper — Books Data Analysis (Python)

---

## 🚀 Overview

This project is a **Web Scraper and Data Analysis Tool** built using Python. It fetches data from a live website, parses HTML content, extracts structured information, and performs basic analytics.

### 🔹 Detailed Description

Developed a web scraping application using Python to fetch and parse HTML content from a public website. Implemented data extraction, cleaning, and transformation logic to convert raw web data into structured format. Performed analysis including price statistics, filtering, and ranking of items. The project follows a modular design, separating fetching, parsing, and processing logic, similar to real-world backend scraping and data processing systems.


##  Key Concepts Used

* HTTP Requests using `requests`
* HTML Parsing using `BeautifulSoup`
* Data extraction & cleaning
* List of dictionaries (JSON-like structure)
* Sorting, filtering, and aggregation
* CSV export

# ════════════════════════════════════════════════════════════════════════════════════════════


## 📂 Project Structure

```bash
PROJECT 3 — Web Scraper (requests + BeautifulSoup)
│
├── scraper.py           # Main script (fetch + parse + analysis)
├── books_report.csv    # Output file (generated)
```

# ════════════════════════════════════════════════════════════════════════════════════════════

## ⚙️ How It Works
```bash
Website → Fetch HTML → Parse → Extract Data → Analyze → Save CSV
```


## 🌍 Data Source

Scraped from:

```bash
http://books.toscrape.com
```

👉 This is a **public test website** designed specifically for scraping practice.

# ════════════════════════════════════════════════════════════════════════════════════════════


## 📊 Features

### 🔹 Data Fetching

* Sends HTTP request to website
* Retrieves raw HTML content

### 🔹 Data Extraction

Extracts:

* 📘 Book Title
* 💰 Price
* ⭐ Rating

### 🔹 Data Cleaning

* Handles encoding issues (e.g., `Â£51.77`)
* Converts price into numeric format

### 🔹 Data Analysis

* Total number of books
* Average price
* Highest & lowest priced books
* Top expensive books

### 🔹 Filtering

* Filter books by rating (e.g., 5-star books)

### 🔹 CSV Export

Saves scraped data into:

```bash
books_report.csv
```

# ════════════════════════════════════════════════════════════════════════════════════════════

## ▶️ How to Run

### 1. Install dependencies

```bash
pip install requests beautifulsoup4
```
### 2. Run the script

```bash
python scraper.py
```

## 📌 Example Output

* Overview statistics
* Top 5 expensive books
* Filtered results (e.g., 5-star books)
* CSV file with all records

# ════════════════════════════════════════════════════════════════════════════════════════════

