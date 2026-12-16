from nasa_api import get_apod

data = get_apod("2001-05-20")

print(data["title"])
print(data["date"])
print(data["image_url"])