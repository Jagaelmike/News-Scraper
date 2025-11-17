# News Headlines Scraper

## Overview
Python script to fetch top headlines from a news website using `requests` and `BeautifulSoup`.

## Files
- `scrape_headlines.py` - the scraper script
- `headlines.txt` - sample output (one headline per line)

## How to run
1. Install dependencies:
2. Run:


## Notes
- Edit `NEWS_URL` in `scrape_headlines.py` to change target site.
- If the scraper doesn't extract headlines, inspect the target site's HTML and update selectors in `extract_headlines()`.
- Follow website scraping policies (robots.txt and terms of service).
