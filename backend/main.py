"""Entry point of the backend (application layer).

Here the app is created and it is the file that starts the backend serve. It's job is wiring: it registers each feature's router.
It holds no endpoints or logic, so it stays small however many features the app gets.

Start the backend from inside ``backend/``: uv run fastapi dev main.py
"""

from fastapi import FastAPI

from routers.books_router import BooksRouter

app = FastAPI()

app.include_router(BooksRouter)

