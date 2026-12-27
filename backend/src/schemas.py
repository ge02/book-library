"""This defines the structure of the new entries of items to the DB."""

from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict

from src.models import BookStatus

# TODO: think about other validation methods other than min_lenght=3, e.g. what about the book ``It`` by Stephen King
class BookCreate(BaseModel):
    title: str = Field(min_length=3)
    authors: str = Field(min_length=3)

class BookRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    authors: str
    status: BookStatus
    created_at: datetime