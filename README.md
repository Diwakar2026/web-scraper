# Proxy Rotating Web Scraper

## Overview

This project is a Python-based web scraper that demonstrates basic proxy rotation, retry handling, user-agent randomization, and HTML parsing.

The scraper sends HTTP requests, extracts webpage information, and stores the scraped data in JSON format.

---

## Features

- Random user-agent generation
- Retry mechanism with exponential backoff
- HTML parsing using BeautifulSoup
- JSON export functionality
- Basic proxy support structure
- Error handling for failed requests

---

## Technologies Used

- Python 3
- requests
- BeautifulSoup4
- fake-useragent

---

## Installation

Install required packages:

```bash
pip3 install requests beautifulsoup4 fake-useragent
```

---

## How to Run

```bash
python3 scraper.py
```

---

## Output

The scraper extracts:
- Page title
- Main headings

Scraped data is saved in:

```text
scraped_data.json
```

---

## Project Structure

```text
web-scraper/
│
├── scraper.py
├── proxies.txt
├── scraped_data.json
├── requirements.txt
└── README.md
```

---

## Learning Outcomes

- HTTP requests handling
- HTML parsing
- JSON file operations
- Retry mechanisms
- Proxy handling concepts
- User-agent rotation