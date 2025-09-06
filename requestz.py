import requests as req
import os
from urllib.parse import urlparse

def main():
    print("Welcome to requests!")
    print("We help you download images from the web.\n")

    #Get URL from user
    url = input("Enter the image URL: ")

    try:
        #create directory
        os.makedirs("Fetched_Images", exist_ok=True)

        #fetch image
        response = req.get(url, timeout=10)
        response.raise_for_status()# raise error for bad responses

        #extract filename from image generated
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:
            filename = "downloaded_image.jpg"

        #save image
        filepath = os.path.join("Fetched_Images", filename)

        with open(filepath, 'wb')as file:
            file.write(response.content)
        
        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        print("\nConnection strengthened. Community enriched.")

    except req.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

if __name__ == "__main__":
    main()