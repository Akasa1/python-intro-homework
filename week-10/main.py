import requests
import sys
import os

API_URL = "https://openlibrary.org/search.json"

def fetch_data():
    """Fetch data from the API. Returns a list of dictionaries."""
    params = {"q": "python", "limit": 10}
    response = requests.get(API_URL, params=params)
    response.raise_for_status()
    return response.json()


def process_data(data):
    """Extract or transform the fields you need. Returns a list of dictionaries."""
    records = data.get("docs", [])
    result = []
    
    for record in records:
        authors = record.get("author_name", ["Unknown"])
        result.append({
            "title": record.get("title", "Unknown"),
            "author": authors[0] if authors else "Unknown",
            "year": record.get("first_publish_year", "Unknown"),
        })
        
    return result


def display_results(results):
    """Print results to the terminal in a readable format."""
    pass


def main():
    """Entry point for the CLI tool."""
    data = fetch_data()
    records = process_data(data)
    print(records[:3])
   # print(type(data))
    #print(data.keys())


if __name__ == "__main__":
    main()