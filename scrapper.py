# ═══════════════════════════════════════════════════════════════
# PROJECT 3 — Web Scraper (Requests + BeautifulSoup)
#
# NODE.JS SIMILARITY:
#   requests.get()        ≈  axios.get() / fetch()
#   BeautifulSoup         ≈  cheerio (HTML parsing)
#   soup.find_all()       ≈  $('selector')
#   attrs / text          ≈  element.attr() / element.text()
#   list[dict]            ≈  array of objects
#   CSV writing           ≈  fs.writeFileSync()
#
# RUN: python scraper.py
# ═══════════════════════════════════════════════════════════════

import requests
from bs4 import BeautifulSoup
import csv
import os
from typing import List, Dict


# ── Helper: Print Section Header ──────────────────────────────
def header(title: str) -> None:
    print(f"\n{'═'*55}")
    print(f"  {title}")
    print(f"{'═'*55}")


# ═══════════════════════════════════════════════════════════════
# FETCH HTML — like API call in Node.js (axios / fetch)
# ═══════════════════════════════════════════════════════════════

def fetch_html(url: str) -> str:
    """
    Fetch raw HTML from a webpage.

    Node.js:
        const res = await axios.get(url)
        return res.data
    """
    print(f"  → Fetching: {url}")

    response = requests.get(url)

    if response.status_code != 200:
        raise Exception(f"Failed to fetch page: {response.status_code}")

    return response.text


# ═══════════════════════════════════════════════════════════════
# PARSE HTML — like cheerio.load(html)
# ═══════════════════════════════════════════════════════════════

def parse_books(html: str) -> List[Dict]:
    """
    Extract book data from HTML.

    Target site:
    http://books.toscrape.com

    Each book:
    - title
    - price
    - rating
    """
    soup = BeautifulSoup(html, "html.parser")

    books = []

    # Each book is inside <article class="product_pod">
    items = soup.find_all("article", class_="product_pod")

    for item in items:
        title = item.h3.a["title"]

        raw_price = item.find("p", class_="price_color").text

        # Remove all non-numeric characters except dot
        price = float(''.join(c for c in raw_price if c.isdigit() or c == '.'))

        rating_class = item.find("p", class_="star-rating")["class"]
        rating = rating_class[1]  # e.g., "Three", "Five"

        books.append({
            "title": title,
            "price": price,
            "rating": rating
        })

    print(f"  ✔ Extracted {len(books)} books")
    return books


# ═══════════════════════════════════════════════════════════════
# DATA ANALYSIS — like backend processing
# ═══════════════════════════════════════════════════════════════

def stats(data: List[Dict]) -> Dict:
    prices = [book["price"] for book in data]

    return {
        "count": len(prices),
        "total": sum(prices),
        "avg": round(sum(prices) / len(prices), 2),
        "max": max(prices),
        "min": min(prices)
    }


def filter_by_rating(data: List[Dict], rating: str) -> List[Dict]:
    return [book for book in data if book["rating"] == rating]


def top_expensive(data: List[Dict], n: int = 5) -> List[Dict]:
    return sorted(data, key=lambda x: x["price"], reverse=True)[:n]


# ═══════════════════════════════════════════════════════════════
# SAVE DATA — like writing file in Node.js
# ═══════════════════════════════════════════════════════════════

def save_csv(data: List[Dict], filename: str) -> None:
    if not data:
        return

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)

    print(f"  ✔ Data saved → {filename}")


# ═══════════════════════════════════════════════════════════════
# PRINT HELPERS
# ═══════════════════════════════════════════════════════════════

def print_books(data: List[Dict]):
    print(f"  {'#':<4} {'Title':<40} {'Price (£)':>10} {'Rating':>8}")
    print(f"  {'─'*65}")

    for i, book in enumerate(data, 1):
        print(f"  {i:<4} {book['title'][:38]:<40} {book['price']:>10.2f} {book['rating']:>8}")


# ═══════════════════════════════════════════════════════════════
# MAIN — like app.js in Node
# ═══════════════════════════════════════════════════════════════

if __name__ == "__main__":
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    OUTPUT_FILE = os.path.join(BASE_DIR, "books_report.csv")

    URL = "http://books.toscrape.com"

    print("═" * 55)
    print("  Web Scraper — Books Analysis")
    print("═" * 55)

    # 1. Fetch
    html = fetch_html(URL)

    # 2. Parse
    data = parse_books(html)

    # 3. Stats
    header("OVERVIEW")
    s = stats(data)
    print(f"  Total Books : {s['count']}")
    print(f"  Avg Price   : £{s['avg']}")
    print(f"  Highest     : £{s['max']}")
    print(f"  Lowest      : £{s['min']}")

    # 4. Top expensive
    header("TOP 5 MOST EXPENSIVE BOOKS")
    top_books = top_expensive(data)
    print_books(top_books)

    # 5. Filter
    header("FIVE STAR BOOKS")
    five_star = filter_by_rating(data, "Five")
    print_books(five_star[:5])

    # 6. Save
    save_csv(data, OUTPUT_FILE)

    print("\n  Done!\n")