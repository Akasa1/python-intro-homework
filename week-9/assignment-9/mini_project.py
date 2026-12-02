import os
import sys
import requests


def fetch_countries():
    api_key = os.environ.get("RESTCOUNTRIES_API_KEY")
    if not api_key:
        print("Error: RESTCOUNTRIES_API_KEY is not set.")
        sys.exit(1)

    base_url = "https://api.restcountries.com/countries/v5"
    headers = {"Authorization": f"Bearer {api_key}"}

    cleaned = []
    offset = 0
    limit = 25

    try:
        while True:
            params = {
                "response_fields": "names.common,capitals,region,population",
                "limit": limit,
                "offset": offset,
            }
            response = requests.get(base_url, headers=headers, params=params, timeout=10)
            if response.status_code != 200:
                print(f"Error: API returned status code {response.status_code}.")
                sys.exit(1)

            raw_data = response.json()
            items = raw_data.get("data", {}).get("objects", [])

            for country in items:
                capitals = country.get("capitals")
                capital_name = capitals[0].get("name", "N/A") if capitals else "N/A"

                cleaned.append({
                    "name": country.get("names", {}).get("common", "Unknown"),
                    "capital": capital_name,
                    "region": country.get("region", "Unknown"),
                    "population": country.get("population", 0),
                })

            if not raw_data.get("meta", {}).get("more", False):
                break

            offset += limit

    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        sys.exit(1)

    return cleaned


def search_by_name(countries):
    query = input("Search: ").strip().lower()
    if not query:
        print("Please enter a search term.")
        return

    matches = [c for c in countries if query in c["name"].lower()]

    if not matches:
        print(f'No countries found matching "{query}".')
        return

    for c in matches:
        print(f"{c['name']} — Capital: {c['capital']} | Region: {c['region']} | Population: {c['population']:,}")


def filter_by_region(countries):
    region = input('Enter region (e.g., "Africa", "Asia", "Europe"): ').strip()
    if not region:
        print("Please enter a region name.")
        return

    matches = [c for c in countries if c["region"].lower() == region.lower()]

    if not matches:
        print(f'No countries found in region "{region}".')
        return

    sorted_matches = sorted(matches, key=lambda c: c["population"], reverse=True)

    print(f"\nCountries in {region.title()} ({len(sorted_matches)} found):")
    for c in sorted_matches:
        print(f"{c['name']} — Capital: {c['capital']} | Population: {c['population']:,}")


def main():
    countries = fetch_countries()

    while True:
        print("\n=== Country Explorer ===")
        print("1. Search by name")
        print("2. Filter by region")
        print("3. Quit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            search_by_name(countries)
        elif choice == "2":
            filter_by_region(countries)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()