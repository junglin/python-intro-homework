import requests
import os


url = "https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population"

api_key = os.environ.get("RESTCOUNTRIES_API_KEY", "rc_live_demo").strip()
headers = {"Authorization": f"Bearer {api_key}"}

response = requests.get(url, headers=headers, timeout=10)
response.raise_for_status()

countries = response.json()["data"]["objects"]

for item in countries[:10]:
    print(item["names"]["common"])