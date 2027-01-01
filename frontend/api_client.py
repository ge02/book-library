import httpx

from src.schemas import Book

class LibraryClient:
    """This is the API client for the library backend to for the CRUD functions of the postgred DB."""

    def __init__(
            self,
            library_url: str,
            timeout: float = 20,
        ):
        self._http = httpx.Client(base_url=library_url, timeout=timeout)

    def search_books(self, query: str) -> list[Book]:
        response = self._request("GET", "/books", params={"q": query})
        return [Book.model_validate(item) for item in response.json()]
    
    def post_book(self, title: str, authors: str, isbn: str | None) -> Book:
        response = self._request(
            method="POST",
            path="/books",
            json={
                "title": title,
                "authors": authors,
                "isbn": isbn or None, # empty field -> None instead of ""
            }
        )
        return Book.model_validate(response.json())

    def get_book_by_id(self, book_id: int) -> Book:
        # return self._http.get(f"/books/{book_id}")
        response = self._request(
            method="GET",
            path=f"/books/{book_id}",
        )
        return Book.model_validate(response.json())

    def _request(self, method: str, path: str, **kwargs) -> httpx.Response:
        try:
            response = self._http.request(method, path, **kwargs)
        except httpx.ConnectError:
            raise LibraryApiError("The library backend is not reachable.")
        except httpx.TimeoutException:
            raise LibraryApiError("The library backend took too long to answer.")
    
        if response.status_code == 422:
            raise LibraryApiError(f"Invalid input: {response.json()['detail']}")
        if response.status_code >= 500:
            raise LibraryApiError("The library backend had an internal error.")
        if response.status_code >= 400:
            raise LibraryApiError(f"Request failed: {response.status_code}")
        return response

class LibraryApiError(Exception):
    """Raised by the Libraryclient for every failed backenf call, with a reason the UI can show."""

    def __init__(self, reason: str):
        super().__init__(reason)
        self.reason = reason
