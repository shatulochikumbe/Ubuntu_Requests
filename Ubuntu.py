import os
import requests
from urllib.parse import urlparse

def fetch_image(url):
    # Directory where images will be stored
    folder = "Fetched_Images"
    os.makedirs(folder, exist_ok=True)

    try:
        # Fetch image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise exception for HTTP errors

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # Generate a fallback filename if not present
        if not filename:
            filename = "downloaded_image.jpg"

        file_path = os.path.join(folder, filename)

        # Save image in binary mode
        with open(file_path, "wb") as f:
            f.write(response.content)

        print(f"✅ Image saved as: {file_path}")

    except requests.exceptions.RequestException as e:
        print(f"⚠️ Failed to fetch image from {url}: {e}")

if __name__ == "__main__":
    url = input("https://www.pexels.com/photo/a-trees-with-fallen-leaves-on-the-ground-14421190/").strip()
    fetch_image(url)
