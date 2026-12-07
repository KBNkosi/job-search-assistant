import json

from .providers.serpapi import search_jobs


def main():
    query = "Junior Data Analyst in Gauteng, South Africa"

    response_data = search_jobs(query)

    jobs = response_data.get("jobs_results", [])

    print(f"Total jobs retrieved: {len(jobs)}")

    with open(
        "serpapi_response.json", "w", encoding="utf-8"
    ) as file:
        json.dump(
            response_data,
            file,
            indent=2,
            ensure_ascii=False
        )

    print("SerpApi response saved successfully.")


if __name__ == "__main__":
    main()