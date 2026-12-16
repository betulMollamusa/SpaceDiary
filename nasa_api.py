
import requests
from datetime import datetime

BASE_URL = "https://science.nasa.gov/wp-json/wp/v2/apod-basic"


def get_apod(date=None):
    if date:
        formatted_date = datetime.strptime(
            date, "%Y-%m-%d"
        ).strftime("%y%m%d")

        url = f"{BASE_URL}/{formatted_date}"
        response = requests.get(url, timeout=20)

    else:
        response = requests.get(
            BASE_URL,
            params={"per_page": 1},
            timeout=20
        )

    response.raise_for_status()

    data = response.json()

    if isinstance(data, list):
        if not data:
            raise ValueError("Bu tarihte içerik bulunamadı.")
        data = data[0]

    return {
        "title": data.get("title"),
        "date": data.get("date"),
        "explanation": data.get("explanation"),
        "image_url": data.get("hdurl"),
        "media_type": data.get("media_type"),
        "page_url": data.get("permalink")
    }
