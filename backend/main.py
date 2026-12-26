from fastapi import FastAPI

from src.schemas import NewBook

app = FastAPI()

@app.post("/newBook/")
def create_item(newBook: NewBook):
    return newBook

@app.get("Books/{book_id}")
def read_item(book_id: int, q: str | None = None):
    return {"book_id": book_id, "q": q}