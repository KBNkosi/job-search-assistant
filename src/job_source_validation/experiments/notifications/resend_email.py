import os

import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("RESEND_API_KEY")
RECIPIENT_EMAIL = os.getenv("TEST_RECIPIENT_EMAIL")

API_URL = "https://api.resend.com/emails"


def send_test_email():
    if not API_KEY or not RECIPIENT_EMAIL:
        raise ValueError("Missing email configuration in .env")

    headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}

    # Mock job digest to validate email delivery.
    payload = {
        "from": "Job Search Assistant <onboarding@resend.dev>",
        "to": [RECIPIENT_EMAIL],
        "subject": "Job Search Assistant - Test Notification",
        "html": """
            <h2>Your latest job matches</h2>
            <p>This is a test notification containing sample vacancies.</p>

            <h3>Junior Data Analyst</h3>
            <p>Location: Johannesburg, Gauteng</p>
            <p>Suitability: Strong</p>

            <h3>Graduate Software Developer</h3>
            <p>Location: Midrand, Gauteng</p>
            <p>Suitability: Strong</p>
        """,
    }

    print("Sending test email...", flush=True)

    response = requests.post(API_URL, headers=headers, json=payload, timeout=30)

    print("Status code:", response.status_code)
    print("Response:", response.text)

    response.raise_for_status()


if __name__ == "__main__":
    send_test_email()
