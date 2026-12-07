import os

import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("SERPAPI_API_KEY")
BASE_URL = "https://serpapi.com/search.json"

def search_jobs(query):
    if not API_KEY:
        raise ValueError("SerpApi API key is missing.")

    params = {
        "engine": "google_jobs",
        "q": query,
        "gl": "za",
        "hl": "en",
        "api_key": API_KEY
    }

    response = requests.get(
        BASE_URL,
        params=params,
        timeout=60
    )

    # Avoid exposing the API key through an HTTP exception URL.
    if not response.ok:
        raise RuntimeError(
            f"SerpAPI HTTP error: {response.status_code}"
        )

    data = response.json()

    # SerpAPi can also report errors inside the JSON response.
    if data.get("error"):
        raise RuntimeError("SerpAPi returned an API error.")

    return data

