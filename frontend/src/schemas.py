"""these are the frontend schmeas (data contract with the backend).

The schemas describe the data the frontend receives from the backend API, written as Pydantic classes:
- one class = the shape of one response.
the API client uses them to turn the JSON responses into typed Python objects (``Book.model_validate(...)``), so the rest of the frontend works with ``book.title``
instead of raw dicsts and never touches HTTP or JSON.

Validating here measn and unexpected response from the backend fails once, in the client, with a clear error instead of breaking somewhere in the UI.

The frontend cannot import backend code, so ``Book``mirrors the backend's ``BookRead`` (see ``backend/src/schemas.py``).
If a field changes in the backend, it has to be changed here too.
"""
from datetime import datetime
from typing import Literal
from pydantic import BaseModel, ConfigDict

class Book(BaseModel):
    id: int
    title: str
    authors: str
    isbn: str | None
    status: Literal["available", "lent"]
    created_at: datetime
