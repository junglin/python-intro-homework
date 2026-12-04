import requests

url = "https://api.agify.io/?name=michael"
params = {"name": "michael"}

response = requests.get(url, params=params)

data = response.json()

order_data = {
    "name": data["name"],
    "age": data["age"],
    "count": data["count"]
}

print(f"Status Code: {response.status_code}")
print(f"Response: {order_data}")