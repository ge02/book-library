import httpx

class LibraryClient:
    """This is the API client for the library backend to for the CRUD functions of the postgred DB."""

    def __init__(
            self,
            library_url: str,
            timeout: float = 20,
        ):
        self._http = httpx.Client(base_url=library_url, timeout=timeout)

    def search_book(self, query: str) -> httpx.Response:
        return self._http.get("/books", params={"q": query})
    
    def post_book(self, title: str, authors: str, isbn: str | None) -> httpx.Response:
        return self._http.post(
            "/books",
            json={"title": title, "authors": authors, "isbn": isbn},
        )

    def get_book_by_id(self, book_id: int) -> httpx. Response:
        return self._http.get(f"/books/{book_id}")
