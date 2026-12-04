import requests
import os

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

def filter_by_region(countries, region_name):
    matching_countries = []

    for country in countries:
        if country["region"].lower() == region_name.lower():
            matching_countries.append(country)

    if len(matching_countries) == 0:
        print("No countries found in this region.")
        return

    sorted_countries = sorted(matching_countries,
        key=lambda country: country["population"],
        reverse=True)

    for country in sorted_countries:
        print_country(country)
       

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
    print("2. Search by region")
    print("3. Quit")

    choice = input("Choose an option (1-3): ")
    
    if choice == "1":
        search_term = input("Enter a country name:")
        search_country(countries, search_term)

    elif choice == "2":
        region_name = input("Enter a region: ")
        filter_by_region(countries, region_name)
    
    elif choice == "3":
        print("Goodbye! Thank you for exploring.")
        break

    else:
        print("Invalid choice. Please enter 1, 2 or 3.")
    
    


