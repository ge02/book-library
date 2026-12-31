"""This defines how the data tables of the books look like. The goal is to describe the data as python classes. One class = one table, one attribute = one column."""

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

