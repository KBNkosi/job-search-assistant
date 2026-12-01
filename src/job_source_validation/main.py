import json
import os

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

def extract_jobs(response_data):
    raw_jobs = response_data.get("data", [])
    jobs = []

    for job in raw_jobs:
        extracted_job = {
            "job_id": job.get("job_id"),
            "title": job.get("job_title"),
            "company": job.get("employer_name"),
            "location": job.get("job_location"),
            "employment_type": job.get("job_employment_type"),
            "publisher": job.get("job_publisher"),
            "posted_at": job.get("job_posted_at_datetime_utc"),
            "is_remote": job.get("job_is_remote"),
            "application_url":job.get("job_apply_link"),
            "description": job.get("job_description"),
            "salary": job.get("job_salary")
        }

        jobs.append(extracted_job)

    return jobs


def main():
    with open("sample_response.json", "r", encoding="utf-8") as file:
        response_data = json.load(file)

        jobs = extract_jobs(response_data)

        print(f"Total jobs extracted: {len(jobs)}")

        if jobs:
            print(json.dumps(jobs[0], indent=2, ensure_ascii=False))
    # query = "Junior Data Analyst in Gauteng, South Africa"

    # results = search_jobs(query)

    # print(json.dumps(results, indent=2, ensure_ascii=False))



if __name__ == "__main__":
    main()