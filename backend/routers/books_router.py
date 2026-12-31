"""This is the book router (HTTP layer).

The roter defines the HTTP endpoints for the books resource, grouped under the ``/books`` prefix and the "books" tag in ``/docs``.
It takes incoming requests, vlaidates them against ydantic schemas, gets a database session and sets the response model and status code.
It contains no business logic, it hands the work to the service and returns the result.
"""
from typing import Annotated
from sqlalchemy.orm import Session
from src.database import get_session

from fastapi import APIRouter, Depends, status, HTTPException
from src.schemas import BookCreate, BookRead

from service import books_service

SessionDep = Annotated[Session, Depends(get_session)]

BooksRouter = APIRouter(prefix="/books", tags=["books"])

# Adding new books to the db
@BooksRouter.post("", response_model=BookRead, status_code=status.HTTP_201_CREATED)
def create_book(book: BookCreate, session: SessionDep):
    return books_service.create_book(book, session)

# Searching the db for books by author or book title
@BooksRouter.get("", response_model=list[BookRead])
def search_books(session: SessionDep, q: str | None = None):
    return books_service.search_book(session, q)

# TODO: check what async does and try out what the difference between async def and def is
@BooksRouter.get("/{book_id}", response_model=BookRead)
def get_book_by_id(session: SessionDep, book_id: int):
    book = books_service.get_book_by_id(session, book_id)
    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Book with id {book_id} not found.")
    return book
