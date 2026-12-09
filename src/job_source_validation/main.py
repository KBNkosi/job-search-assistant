import json

import requests

companies = {
    "mama_money": {
        "ats": "lever",
        "url": "https://api.lever.co/v0/postings/mamamoney",
        "params": {"mode": "json"},
    },
    "ozow": {
        "ats": "ashby",
        "url": "https://api.ashbyhq.com/posting-api/job-board/ozow",
        "params": {"includeCompensation": "true"},
    },
    "luno": {
        "ats": "greenhouse",
        "url": "https://boards-api.greenhouse.io/v1/boards/luno/jobs",
        "params": {"content": "true"},
    },
}


def main():
    for company, config in companies.items():
        print(f"\nTesting {company} via {config['ats']}")

        try:
            response = requests.get(config["url"], params=config["params"], timeout=60)

            response.raise_for_status()
            result = response.json()

            # Preserve each ATS response for analysis.
            filename = f"ats_{company}_response.json"

            with open(filename, "w", encoding="utf-8") as file:
                json.dump(result, file, indent=2, ensure_ascii=False)

            jobs = result if isinstance(result, list) else result.get("jobs", [])

            print(f"Jobs retrieved: {len(jobs)}")
            print(f"Response saved to {filename}")

        except (requests.RequestException, ValueError) as error:
            print(f"Request failed: {error}")


if __name__ == "__main__":
    main()
