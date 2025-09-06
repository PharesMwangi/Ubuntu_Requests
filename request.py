import requests as req
import os
from urllib.parse import urlparse
import hashlib

def get_safe_filename(url, content):
    '''generate a safe filename using hash and URL content'''
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)

    if not filename:
        filename = "downloaded_image.jpg"

    #create hash to avoid duplicates
    file_hash = hashlib.md5(content).hexdigest()[:10]
    name, ext = os.path.splitext(filename)
    return f"{name}_{file_hash}{ext or '.jpg'}"

def main():
    print("Welcome to requests!")
    print("We help you download images from the web with ease!\n")

    #get url from user
    urls = input("Input the image URLS (separated by comma): ").split(',')

    
        #create directory
    os.makedirs("Fetched_Images", exist_ok=True)

    for url in urls:
        url = url.strip()
        if not url:
            continue
            
        try:
                #add  headers
                headers = {
                    "User-Agent": "Mozilla/5.0 (Compatible; ImageFetcher/1.0)",
                    "Accept": "image/*"
                }

                response = req.get(url, headers = headers, timeout=10)
                response.raise_for_status()

                #security check to ensure its an image
                content_type = response.headers.get('Content-Type', '')
                if not content_type.startswith('image/'):
                    print(f"✗ Skipped non-image URL: {url}")
                    continue

                #prevent duplicate
                filepath = os.path.join("Fetched_Images", get_safe_filename(url, response.content))
                    
                if os.path.exists(filepath):
                    print(f"✗ Duplicate skipped: {filepath}")
                    continue

                #save image
                with open(filepath, 'wb')as file:
                    file.write(response.content)

                print(f"✓ Successfully fetched: {os.path.basename(filepath)}")
                print(f"✓ Image saved to {filepath}")

        except req.exceptions.RequestException as e:
            print(f"✗ Connection error for {url}: {e}")
        except Exception as e:
            print(f"✗ An error occurred for {url}: {e}")

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()