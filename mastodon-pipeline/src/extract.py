import requests
import os
from dotenv import load_dotenv

load_dotenv()

ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")

def fetch_posts():
    url = "https://mastodon.social/api/v1/timelines/tag/news?limit=20"

    headers = {
        "Authorization": f"Bearer {ACCESS_TOKEN}"
    }

    response = requests.get(url, headers=headers)

    print("Status:", response.status_code)

    if response.status_code == 200:
        data = response.json()
        print("Posts fetched:", len(data))
        return data
    else:
        print("API Error:", response.text)
        return []