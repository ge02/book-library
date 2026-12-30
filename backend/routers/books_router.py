"""This is the book router (HTTP layer).

The roter defines the HTTP endpoints for the books resource, grouped under the ``/books`` prefix and the "books" tag in ``/docs``.
It takes incoming requests, vlaidates them against ydantic schemas, gets a database session and sets the response model and status code.
It contains no business logic, it hands the work to the service and returns the result.
"""

from typing import Annotated
from sqlalchemy.orm import Session
from src.database import get_session

from fastapi import APIRouter, Depends, status
from src.schemas import BookCreate, BookRead

from service import books_service

SessionDep = Annotated[Session, Depends(get_session)]

BooksRouter = APIRouter(prefix="/books", tags=["books"])

@BooksRouter.post("", response_model=BookRead, status_code=status.HTTP_201_CREATED)
def create_book(book: BookCreate, session: SessionDep):
    return books_service.create_book(book, session)
