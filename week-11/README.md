# Open Library Book Search CLI

A Python command-line application that queries the **[Open Library Search API](https://openlibrary.org/dev/docs/api/search)** (`https://openlibrary.org/search.json`) by book title, author, or topic, cleans and validates the returned JSON records, prints formatted results to the terminal, and exports the cleaned dataset to a timestamped CSV file.

**Extension Track Chosen:** Option B — Data Pipeline & CSV Export

## Setup & Installation

1. **Clone the repository and navigate into the project folder:**
   ```bash
   git clone <your-repo-url>
   cd <your-repo-folder>


Data Cleaning Decisions
To transform raw, nested Open Library API dictionaries into a clean, flat CSV table (title, author, year), I applied the following field-by-field cleaning rules inside process_data():

title (Missing Title Filtering): Records missing a title key or containing an empty string are filtered out before transformation using is_valid() (bool(record.get("title"))). A book record without a title cannot be meaningfully identified in terminal output or the exported CSV, so dropping incomplete rows prevents blank entries.

author (List Extraction & Fallback Default): The API returns author_name as a list of strings that may be missing or empty. I safely retrieve the field using record.get("author_name", ["Unknown"]) and extract the first element (authors[0] if authors else "Unknown"), preventing KeyError or IndexError while ensuring a single string value per CSV row.

year (Integer Type Coercion): Because first_publish_year can be absent, None, or non-numeric on older catalog records, I coerce it to an int inside a try/except (ValueError, TypeError) block and default missing or invalid values to 0. Keeping year strictly numeric preserves consistent column data types in the exported CSV, while display_results() renders 0 as Unknown for readability in the terminal.

Excluded Fields: Nested arrays and internal catalog identifiers (such as ia, seed, edition_key, and cover_i) were excluded so the CSV export stays focused on readable bibliographic metadata.


python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install requests
python main.py
Enter a book title, author, or topic to search: python programming

10 book(s) found:
----------------------------------------
Python Crash Course
  Author: Eric Matthes
  First Published: 2015
----------------------------------------
...
Exported 10 records to books.csv.

## video link 
https://youtu.be/SdsXG8DivKI

