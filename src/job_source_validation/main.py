import json
import os

import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("HEADCOUNTLABS_API_KEY")
URL = "https://api.headcountlabs.com/v1/jobs"

headers = {"Authorization": f"Bearer {API_KEY}"}

searches = {
    "junior_data_analyst_sa": {
        "title_advanced": (
            '("data analyst" OR "BI analyst" OR '
            '"business intelligence analyst") AND '
            "(junior OR graduate OR intern OR trainee)"
        ),
        "country": "ZA",
        "limit": 50,
    }
}


def main():
    if not API_KEY:
        raise ValueError("HEADCOUNTLABS_API_KEY is missing")

    for name, params in searches.items():
        print(f"\nTesting: {name}")

        search_params = {**params, "currentness": "current", "include": "company"}

        try:
            response = requests.get(
                URL, headers=headers, params=search_params, timeout=100
            )

            response.raise_for_status()
            result = response.json()

            filename = f"headcount_{name}_response.json"

            with open(filename, "w", encoding="utf-8") as file:
                json.dump(result, file, indent=2, ensure_ascii=False)

            jobs = result.get("data", [])

            print(f"Jobs retrieved: {len(jobs)}")
            print(f"More results: {bool(result.get('next_cursor'))}")
            print(f"Response saved to {filename}")

        except (requests.RequestException, ValueError) as error:
            print(f"Request failed: {error}")


if __name__ == "__main__":
    main()
