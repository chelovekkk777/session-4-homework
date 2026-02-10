import requests
import random
import os

# Configuration
API_URL = "https://official-joke-api.appspot.com/random_joke"
CACHE_FILE = "jokes_cache.txt"

def save_to_cache(joke_text):
    """Saves a new joke to the file if it's not already there."""
    existing_jokes = []
    if os.path.exists(CACHE_FILE):
        with open(CACHE_FILE, "r") as f:
            existing_jokes = [line.strip() for line in f.readlines()]
    
    if joke_text not in existing_jokes:
        with open(CACHE_FILE, "a") as f:
            f.write(joke_text + "\n")

def get_joke():
    try:
        # 1. Try to fetch from the API (with a 3-second timeout for 'slow' internet)
        response = requests.get(API_URL, timeout=3)
        response.raise_for_status()
        data = response.json()
        
        # Format the joke
        joke = f"{data['setup']} - {data['punchline']}"
        
        # 2. Automatically save to file
        save_to_cache(joke)
        print(f"Fresh Joke: {joke}")

    except (requests.exceptions.RequestException, requests.exceptions.Timeout):
        # 3. Fallback logic if internet is slow or down
        print("⚠️ Your internet is slow or offline. Loading a saved joke...")
        
        if os.path.exists(CACHE_FILE):
            with open(CACHE_FILE, "r") as f:
                jokes = f.readlines()
                if jokes:
                    print(f"Saved Joke: {random.choice(jokes).strip()}")
                else:
                    print("No jokes saved yet. Connect to the internet once to build your cache!")
        else:
            print("Error: No internet and no cache file found.")

if __name__ == "__main__":
    get_joke()