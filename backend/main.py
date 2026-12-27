"""This is the main script that puts all components form ``src/`` together and runs the backend.

Statement to start the backend: psql --version\ncreatedb librarys
"""

from typing import Annotated

from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from src.models import BookModel
from src.schemas import BookCreate, BookRead
from src.database import get_session

app = FastAPI()

SessionDep = Annotated[Session, Depends(get_session)]

@app.post("/Book/")
def create_item(book: BookCreate, session: SessionDep):
    # convert pydantic-format into alchemy-format
    db_book = BookModel(**book.model_dump())
    session.add(db_book)
    session.commit()
    session.refresh(db_book)
    return db_book

@app.get("/Books/{book_id}")
def read_item(book_id: int, q: str | None = None):
    return {"book_id": book_id, "q": q}
