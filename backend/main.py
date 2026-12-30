"""Entry point of the backend: creates the FastAPI app and defines the endpoints.

Start the backend from inside ``backend/``: uv run fastapi dev main.py
"""

from typing import Annotated

from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session

from src.models import BookModel
from src.schemas import BookCreate, BookRead
from src.database import get_session

app = FastAPI()

SessionDep = Annotated[Session, Depends(get_session)]

@app.post("/books", response_model=BookRead, status_code=status.HTTP_201_CREATED)
def create_book(book: BookCreate, session: SessionDep):
    # convert pydantic-format into alchemy-format
    db_book = BookModel(**book.model_dump())
    session.add(db_book)
    session.commit()
    session.refresh(db_book)
    return db_book

@app.get("/books/{book_id}")
def read_item(book_id: int, q: str | None = None):
    return {"book_id": book_id, "q": q}
