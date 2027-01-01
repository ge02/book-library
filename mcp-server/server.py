import os
import requests
import httpx

from dotenv import load_dotenv
from mcp.server import MCPServer

mcp = MCPServer("BookServer")

load_dotenv() # copies the values from .env into the environment
library_url=os.environ["LIBRARY_API_URL"]

# OpenLibrary API
BASE = "https://openlibrary.org"
HEADERS = {"User-Agent": "library-mcp (antho.g@gmx.de)"}

@mcp.tool()
def hello(name: str) -> str:
    """Placeholder tool that returns a greeting message. Only tests the setup. Remove after testing."""
    return f"Hello, {name}!"

@mcp.tool()
def search_library_books(query: str) -> list[dict]:
    """Search the user's own book library by exact title or author.

    Use this when the user asks about books they own, e.g. whether a book
    is in their library or whether it is available or lent out. Do not use
    it for general book knowledge or recommendations.

    Args:
        query: The full book title or full author name, e.g. "Dune" or
            "Frank Herbert". Matching is exact (case-insensitive), so
            partial words will not find anything.

    Returns:
        A list of books, each with id, title, authors, isbn, status
        ("available" or "lent") and created_at. An empty list means no
        book matched.
    """
    # send a get request
    try:
        response = requests.get(f"{library_url}/books", params={"q": query})

    except requests.RequestException as e:
        raise Exception(f"Error occurred while fetching library books: {e}")
    except requests.ConnectionError as e:
        raise RuntimeError(f"Could not connect to the library backend at {library_url}: {e}")
    # Clear messages
    if response.status_code == 422:
        raise Exception(f"Invalid query parameters provided.")
    if response.status_code >= 500:
        raise Exception("The library backend had an internal error.")
    if response.status_code >= 400:
        raise Exception(f"Request failed with status code {response.status_code}: {response.text}")

@mcp.tool()
def get_book_info_openlibrary(isbn: str) -> dict:
    """Get a book's description and details from the Open Library API by ISBN.

    Use this when the user asks what a book is about. If you only have the title or author, call 
    ``search_library_books`` first to get the book's ISBN.

    Args:
    isbn: The book's ISBN number, e.g. "9780441013593". Do not include hyphens or spaces.

    Returns:
    A dictionary with the book's title, subjects (list of strings) and description (string). If
    no book is found, returns a dictionary with an "error" key and a message.
    """
    try:
        edition = httpx.get(f"{BASE}/isbn/{isbn}.json", headers=HEADERS, follow_redirects=True)
        if edition.status_code == 404:
            return {"error": f"No book found for ISBN {isbn}"}
        edition.raise_for_status()
        edition = edition.json()

        work = {}
        if edition.get("works"):
            work = httpx.get(f"{BASE}{edition['works'][0]['key']}.json", headers=HEADERS)
            work.raise_for_status() # Checks HTTp status code: if 2xx, do nothing, if 4xx or 5xx, raise HTTPStatusError
            work = work.json()
    except httpx.HTTPError as e:
        raise RuntimeError(f"An error occurred while requesting data from Open Library: {e}")
    

    desc = work.get("description") or edition.get("description")
    if isinstance(desc, dict):
        desc = desc.get("value")

    return {
        "title": edition.get("title"),
        "subjects": work.get("subjects", []),
        "description": desc,
    }

if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="127.0.0.1", port=7000)
