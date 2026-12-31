"""These are the API schemas (data contract).

The schemas describe the data going in and out of the API, written as Pydantic classes:
- one class = the shape of one request/response

FastAPI uses them to validate incoming requests (types, ``min_lenght``)j and to turn responses into JSON.
There can be seeral schemas per table, because each action needs different fields:
- ``BookCreate``is what a client may send (no ``id``, ``status``, or ``created_at``, the database sets them)
- ``BookRead``is what a clinet gets back. ``from_attributes=True`` lets it be built directly from a ``BookModel``

The schemas know nothing about the database. How the data is stored is defined in ``models.py``.

"""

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