import requests
import os
#import json

url = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"

api_key = os.environ.get("RESTCOUNTRIES_API_KEY", "").strip()
headers = {"Authorization": f"Bearer {api_key}"}

try:
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    data = response.json()

except requests.exceptions.RequestException as e:
    print(f"Error: Could not reach the server. Check your connection and try again.")
    raise SystemExit

#with open("../data/sample_countries.json", "r") as file:
    #data = json.load(file)

countries = data["data"]["objects"]

print(f"Loaded {len(countries)} countries.")

def search_country(countries, search_term):
    country_found = False
    for country in countries:
        lower_country = country["names"]["common"].lower()
        lower_search = search_term.lower()
        if lower_search in lower_country:
            print_country(country)
            country_found = True
    if country_found == False:
        print("No countries were found.")
       

def print_country(country):
    name = country["names"]["common"]

    if len(country["capitals"]) == 0:
        capital = "N/A"
    else:
        capital = country["capitals"][0]["name"]

    region = country["region"]
    population = country["population"]

    print(f"{name} — Capital: {capital} | Region: {region} | Population: {population:,}")

while True:
    print("\n=== Country Explorer ===")
    print("1. Search by name")
    print("2. Quit")

    choice = input("Choose an option (1-2): ")
    
    if choice == "1":
        search_term = input("Enter a country name:")
        search_country(countries, search_term)
    
    elif choice == "2":
        print("Goodbye! Thank you for exploring.")
        break

    else:
        print("Invalid choice. Please enter 1 or 2.")
    
    


