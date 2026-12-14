# Open Library Book Search CLI

A Python command-line application that queries the **[Open Library Search API](https://openlibrary.org/dev/docs/api/search)** (`https://openlibrary.org/search.json`) by book title, author, or topic, cleans and validates the returned JSON records, prints formatted results to the terminal, and exports the cleaned dataset to a timestamped CSV file.

**Extension Track Chosen:** Option B — Data Pipeline & CSV Export

## Setup & Installation

1. **Clone the repository and navigate into the project folder:**
   ```bash
   git clone <your-repo-url>
   cd <your-repo-folder>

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

