import requests

url = "https://api.agify.io/?name=michael"
params = {"name": "michael"}

response = requests.get(url, params=params)

data = response.json()
print(data)

order_data = {
    "name": data.get("name"),
    "predicted age": data.get("age"),
    "birthday": data.get("birthday", "Not available") 
}

#print(f"Response: {order_data}")
print(f"Name: {order_data.get('name')}")
print(f"Predicted Age: {order_data.get('predicted age')}")
print(f"Birthday: {order_data.get('birthday')}")

