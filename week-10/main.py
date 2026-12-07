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


def process_data(records):
    """Extract or transform the fields you need. Returns a list of dictionaries."""
    pass


def display_results(results):
    """Print results to the terminal in a readable format."""
    pass


def main():
    """Entry point for the CLI tool."""
    data = fetch_data()
    print(data)
   # print(type(data))
    #print(data.keys())


if __name__ == "__main__":
    main()