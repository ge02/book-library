"""This defines the structure of the new entries of items to the DB."""

from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict

from src.models import BookStatus

# TODO: think about other validation methods other than min_lenght=3, e.g. what about the book ``It`` by Stephen King
class BookCreate(BaseModel):
    title: str = Field(min_length=1)
    authors: str = Field(min_length=1)
    isbn: str | None = None

class BookRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    authors: str
    isbn: str | None
    status: BookStatus
    created_at: datetime