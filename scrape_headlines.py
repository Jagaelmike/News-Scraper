"""
scrape_headlines.py
Simple news headlines scraper.
Saves headlines to headlines.txt
"""

import requests
from bs4 import BeautifulSoup
import time
import sys

# CONFIG: change these
NEWS_URL = "https://www.bbc.com/news"   # example — change to your target news page
OUTPUT_FILE = "headlines.txt"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0.0.0 Safari/537.36"
}
REQUEST_TIMEOUT = 10  # seconds
SLEEP_BETWEEN_REQUESTS = 1.0  # keep polite

def fetch_html(url):
    try:
        resp = requests.get(url, headers=HEADERS, timeout=REQUEST_TIMEOUT)
        resp.raise_for_status()
        return resp.text
    except requests.RequestException as e:
        print(f"Request failed: {e}", file=sys.stderr)
        return None

def extract_headlines(html):
    soup = BeautifulSoup(html, "html.parser")

    # Strategy: try several common patterns and collect unique headlines.
    headlines = []

    # 1) common headline tags (h1,h2,h3)
    for tag in soup.find_all(["h1", "h2", "h3"]):
        text = tag.get_text(strip=True)
        if text:
            headlines.append(text)

    # 2) Many sites put headlines inside <a> with special classes.
    #   You can customize this selector after inspecting the target site.
    for a in soup.find_all("a"):
        # skip links that are obviously navigation, short text, or urls
        txt = a.get_text(strip=True)
        if len(txt) > 20 and len(txt) < 200:    # basic filter
            headlines.append(txt)

    # Deduplicate while preserving order
    seen = set()
    unique = []
    for h in headlines:
        if h not in seen:
            seen.add(h)
            unique.append(h)
    return unique

def save_headlines(headlines, filename):
    with open(filename, "w", encoding="utf-8") as f:
        for h in headlines:
            f.write(h + "\n")
    print(f"Saved {len(headlines)} headlines to {filename}")

def main():
    print("Fetching:", NEWS_URL)
    html = fetch_html(NEWS_URL)
    if not html:
        print("No HTML fetched. Exiting.")
        return

    time.sleep(SLEEP_BETWEEN_REQUESTS)  # polite delay
    headlines = extract_headlines(html)

    if not headlines:
        print("No headlines found — you may need to inspect the page and adjust selectors.")
        return

    # Optionally trim and filter out very short items
    filtered = [h for h in headlines if len(h) >= 15][:200]  # keep up to 200
    save_headlines(filtered, OUTPUT_FILE)

if __name__ == "__main__":
    main()
