from fastapi import FastAPI
from pydantic import BaseModel, Field

# TODO: new entry of a book inherits from the DB's model of a book
class NewBook(BaseModel):
    title: str = Field(min_length=3)
    authors: str = Field(min_length=3)
