"""This is the service layer (business logic).

The service holds the actual logic of what creates a book: turning the input data into a database model and saving it.
It's written as plain Python functions that take a session and data, with no knowledge of HTTP or FastAPI.
that makes it reusable from routers, scripts, tests or the future summary agent.
"""
from src.schemas import BookCreate
from src.models import BookModel

from sqlalchemy.orm import Session
from sqlalchemy import select, func

# Adding new books to the db
def create_book(book: BookCreate, data: BookCreate) -> BookModel:
    # convert pydantic-format into alchemy-format
    db_book = BookModel(**book.model_dump())
    data.add(db_book)
    data.commit()
    data.refresh(db_book)
    return db_book

# Searching the db for books by author and title
def search_book(session: Session, q: str | None) -> list[BookModel]:
    # logic for searching for a book case-insensitive
    search = select(BookModel)
    if q:
        search = search.where((func.lower(BookModel.title) == q.lower()) | (func.lower(BookModel.authors) ==  q.lower()))

    return list(session.scalars(search).all())

# Searching a book by id
def get_book_by_id(session: Session, book_id: int) -> BookModel:
    book = session.get(BookModel, book_id)
    return book
