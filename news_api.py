import requests
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("NEWS_API_KEY")
country = "ke"

url = f"https://newsapi.org/v2/everything"

params = {
    "q": "Uganda AND business",
    "language": "en",
    "sortBy": "publishedAt",
    "pageSize": 10,
    "page": 1,
    "apiKey": api_key
}

response = requests.get (url, params=params)

data = response.json()
print("Total results:", data.get("totalResults"))
print("Number of articles:", len(data.get("articles", [])))
print("Status code:", response.status_code)

if response.status_code == 200:
    print("Data received successfullly")

    for article in data["articles"]:
         print ("\nTitle:", article["title"])
         print ("Source:", article["source"]["name"])
         print ("URL:", article ["url"])

elif response.status_code == 401:
    print("API key is invalid or not yet active")

elif response.status_code == 404:
    print(f"Endpoint not found")

else:
    print(f"Unexpected error:{response.status_code}")
    print(response.text)
