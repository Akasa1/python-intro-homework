import csv
from datetime import datetime
import os
import requests

API_URL = "https://openlibrary.org/search.json"


def fetch_data(query):
    """Fetch data from the Open Library API. Returns a dictionary."""
    params = {"q": query, "limit": 10}
    try:
        response = requests.get(API_URL, params=params)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Error: could not fetch data: {e}")
        return {}


def is_valid(record):
    """Return True if the record has a non-empty title."""
    return bool(record.get("title"))


def process_data(data):
    """Clean raw API records and return a list of dicts ready for CSV export.

    Skips records missing a title and normalizes first_publish_year to an int.
    """
    raw_records = data.get("docs", [])
    valid_records = [r for r in raw_records if is_valid(r)]
    cleaned = []

    for record in valid_records:
        authors = record.get("author_name", ["Unknown"])
        author = authors[0] if authors else "Unknown"

        try:
            year = int(record.get("first_publish_year", 0))
        except (ValueError, TypeError):
            year = 0

        cleaned.append({
            "title": record.get("title", "Unknown"),
            "author": author,
            "year": year,
        })

    return cleaned


def display_results(results):
    """Print results to the terminal in a readable format."""
    if not results:
        print("No matching books found.")
        return

    print(f"\n{len(results)} book(s) found:")
    print("-" * 40)
    for book in results:
        year_display = book["year"] if book["year"] else "Unknown"
        print(book["title"])
        print(f"  Author: {book['author']}")
        print(f"  First Published: {year_display}")
        print("-" * 40)


def export_to_csv(records, output_dir="exports"):
    """Export a list of dicts to a timestamped CSV file inside output_dir."""
    if not records:
        print("No records to export.")
        return

    os.makedirs(output_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filepath = os.path.join(output_dir, f"books_{timestamp}.csv")

    fieldnames = list(records[0].keys())
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)
    print(f"Exported {len(records)} records to {filepath}.")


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
    export_to_csv(records)


if __name__ == "__main__":
    main()