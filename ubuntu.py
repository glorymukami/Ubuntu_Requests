import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image():
    # Prompt user for URL
    url = input("Enter the URL of the image: ").strip()
    
    # Create directory if it doesn't exist
    folder_name = "Fetched_Images"
    os.makedirs(folder_name, exist_ok=True)

    try:
        # Try fetching the image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise HTTPError if status != 200

        # Extract filename from URL or generate a unique one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        
        if not filename or "." not in filename:  # No filename or extension in URL
            filename = f"image_{uuid.uuid4().hex}.jpg"

        # Build full path
        filepath = os.path.join(folder_name, filename)

        # Save file in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✅ Image downloaded and saved as {filepath}")

    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP error: {e}")
    except requests.exceptions.ConnectionError:
        print("❌ Connection error. Please check the URL or your internet connection.")
    except requests.exceptions.Timeout:
        print("❌ Request timed out.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_image()
