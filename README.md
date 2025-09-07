# Ubuntu Image Fetcher

**“I am because we are.” – Ubuntu Philosophy**  

A Python tool for mindfully collecting images from the web, inspired by the Ubuntu principle of community and sharing. This program fetches images from given URLs, saves them locally, and organizes them for later appreciation.

---

## Features

- Fetch images from **single or multiple URLs**.
- Saves images in a dedicated folder: `Fetched_Images`.
- Checks **Content-Type** to ensure only images are saved.
- Prevents **duplicate downloads** using content hashing.
- Handles **network errors** and invalid URLs gracefully.
- Polite requests with **custom HTTP headers**.

---

## Requirements

- Python 3.x
- Python libraries:
  - `requests`
  - `beautifulsoup4` (optional if you extend to scrape image URLs from web pages)

Install dependencies via pip:

```bash
pip install requests
pip install beautifulsoup4
