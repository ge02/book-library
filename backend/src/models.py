"""This is the database model (storage layer)

The models describe how the data is stored in PostgreSQL, written as SQLAlchemy classes:
- one class = one table
- one attribute = one column

They are used by the service to build queries (``select``, ``where``) and to save and load rows through the session.
Changes here change the database structure, so every change needs an Alembic migration.
Alembic migration:
- alembic revision --autogenerate -m "message"
- alemgic upgrade head

The models know nothing about HTTP or the API. What the outside world may send or see is defined in ``schemas.py``
"""

from datetime import datetime
from enum import StrEnum

from sqlalchemy import DateTime, Enum, func
from sqlalchemy.orm import Mapped, mapped_column

from src.database import Base

class BookStatus(StrEnum):
    AVAILABLE = "available"
    LENT = "lent"

class BookModel(Base):
    __tablename__ = "books"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    authors: Mapped[str]
    isbn: Mapped[str | None]
    status: Mapped[BookStatus] = mapped_column(
        Enum(
            BookStatus,
            name="book_status",
            values_callable=lambda enum: [member.value for member in enum],
        ),
        server_default=BookStatus.AVAILABLE.value,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

