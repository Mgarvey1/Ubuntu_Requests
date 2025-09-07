import requests
import os
from urllib.parse import urlparse
import hashlib

def generate_unique_filename(content, original_name="downloaded_image.jpg"):
    """
    Generate a unique filename using a hash of the content to avoid duplicates.
    """
    hash_digest = hashlib.md5(content).hexdigest()
    name, ext = os.path.splitext(original_name)
    if not ext:
        ext = ".jpg"
    return f"{name}_{hash_digest[:8]}{ext}"

def fetch_image(url):
    """
    Fetch a single image from the given URL and save it in Fetched_Images.
    """
    try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # Add headers to mimic a browser request (polite scraping)
        headers = {
            "User-Agent": "Ubuntu Image Fetcher/1.0 (+https://example.com)"
        }

        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # Raise exception for bad status codes

        # Check Content-Type to ensure it's an image
        content_type = response.headers.get('Content-Type', '')
        if not content_type.startswith('image'):
            print(f"✗ Skipping URL (not an image): {url}")
            return

        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:
            filename = "downloaded_image.jpg"

        # Prevent duplicates using content hash
        unique_filename = generate_unique_filename(response.content, filename)

        # Save the image
        filepath = os.path.join("Fetched_Images", unique_filename)
        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {unique_filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An unexpected error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Support multiple URLs
    urls = input("Please enter image URLs (comma-separated): ").split(',')

    for url in urls:
        url = url.strip()
        if url:
            fetch_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
