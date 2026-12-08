# Open Library Book Search CLI

A command-line Python tool that queries the Open Library catalog in real time and displays formatted book details—including title, primary author, and first publication year.

## API Used

- **Open Library Search API:** `https://openlibrary.org/search.json`
- Queries books using the `q` parameter and extracts fields from the returned `docs` list (`title`, `author_name`, and `first_publish_year`).

## Setup & Run Instructions

1. Navigate to the `week-10` directory:
   ```bash
   cd week-10

Create and activate a virtual environment:

Bash
python3 -m venv .venv
source .venv/bin/activate
Install the required dependencies:

Bash
pip install -r requirements.txt
Run the program:

Bash
python main.py
How the CLI Interaction Works
When you run main.py, the program prompts you to enter a book title, author, or topic via input().

It sends your search query to the Open Library Search API, parses the matching records, and displays a formatted summary of each book (title, author, and first publication year).

Error & Edge-Case Handling:

Empty input: Prompts you to enter a valid search term instead of making an empty API request.

No matching results: Displays a clear message letting you know no books matched your query.

Network/API errors: Catches connection or HTTP failures gracefully without crashing.


---

### 2. Commit and Push to Your Pull Request

From the root of your `python-intro-homework` repository, stage, commit, and push the new file:

```bash
git add week-10/README.md
git commit -m "Add README.md for week-10 Open Library CLI project"
git push