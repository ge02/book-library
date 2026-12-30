"""This is the service layer (business logic).

The service holds the actual logic of what creates a book: turning the input data into a database model and saving it.
It's written as plain Python functions that take a session and data, with no knowledge of HTTP or FastAPI.
that makes it reusable from routers, scripts, tests or the future summary agent.
"""

from src.schemas import BookCreate
from src.models import BookModel


def create_book(book: BookCreate, data: BookCreate) -> BookModel:
    # convert pydantic-format into alchemy-format
    db_book = BookModel(**book.model_dump())
    data.add(db_book)
    data.commit()
    data.refresh(db_book)
    return db_book
