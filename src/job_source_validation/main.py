import os
import json

import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("JSEARCH_API_KEY")
BASE_URL = "https://api.openwebninja.com/jsearch/search"

def search_jobs(query):
    if not API_KEY:
        raise ValueError("JSearch API key is missing.")

    headers = {
        "x-api-key": API_KEY
    }

    params = {
        "query": query,
        "country": "za",
        "page": 1,
        "num_pages": 1,
        "date_posted": "all"
    }

    response = requests.get(
        BASE_URL,
        headers=headers,
        params=params,
        timeout=60
    )

    # Stop execution if the API returns an HTTP error.
    response.raise_for_status()

    return response.json()


def main():
    query = "Junior Data Analyst in Gauteng, South Africa"

    results = search_jobs(query)

    print(json.dumps(results, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()