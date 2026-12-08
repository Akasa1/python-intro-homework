import requests
import sys
import os

API_URL = "https://openlibrary.org/search.json"

def fetch_data(query):
    """Fetch data from the API. Returns a list of dictionaries."""
    params = {"q": query, "limit": 10}
    try:
        response = requests.get(API_URL, params=params)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Error: could not fetch data: {e}")
        return[]

 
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
    if not results:
        print("No matching books found")
        return
    print(f"\n{len(results)} book(s) found:")
    print("-" * 40)
    for book in results:
        print(book["title"])
        print(f"  Author: {book.get('author', 'Unknown')}")
        print(f"  First Published: {book.get('year', 'Unknown')}")
        print("-" * 40)

def main():
    """Entry point for the CLI tool."""
    query = input("Enter a book title, author, or topic to search: ").strip()
    if not query:
        print("Please enter a search term.")
        return
    
    data = fetch_data(query)
    if not data:
        return
    
    records = process_data(data)
    display_results(records)
    
    #print(records[:3])
    #print(type(data))
    #print(data.keys())
'''  if not records:
        print("No data returned.")
        return

    print(f"Fetched {len(records)} records.")
    print(records[0]). '''

if __name__ == "__main__":
    main()