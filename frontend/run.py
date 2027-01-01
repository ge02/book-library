import os

import streamlit as st
from dotenv import load_dotenv

from api_client import LibraryClient, LibraryApiError

load_dotenv() # copies the values from .env into the environment

@st.cache_resource
def get_client() -> LibraryClient:
    return LibraryClient(library_url=os.environ["LIBRARY_API_URL"])

client = get_client()

st.title("First page")
# Searching books by title
with st.form("search_book_form"):
    book_title = st.text_input(label="Search for book by title", placeholder="e.g. Lord of the Rings")
    searched = st.form_submit_button(label="Search by title")

# Searching books by id
with st.form("search_book_by_id"):
    book_id = st.text_input(label="Search books by id", placeholder="e.g. 999")
    searched_id = st.form_submit_button(label="Search by id")

# Adding books
st.markdown("Adding books:")
with st.form("add_book_form"):
    add_book_title = st.text_input(label="Add book title")
    add_book_author = st.text_input(label="Add book author")
    add_book_isbn = st.text_input(label="Add book ISBN (optional)")
    submitted = st.form_submit_button(label="Add book")

# Button functions
if submitted:
    try:
        book = client.post_book(
            title=add_book_title,
            authors=add_book_author,
            isbn=add_book_isbn
        )
    except LibraryApiError as e:
        st.error(e.reason)
    else:
        st.success(f"Added '{book.title}' (id {book.id}).")


if searched:
    try:
        books = client.search_books(query=book_title)
    except LibraryApiError as e:
        st.error(e.reason)
    else: # else as in what happens if the program does not catch an exception while trying books = client.search_books()
        if books:
            st.dataframe([
                {
                    "Title": book.title,
                    "Authors": book.authors,
                    "ISBN": book.isbn,
                    "Available": book.status == "available",
                }
                for book in books
            ])
        else:
            st.info("No books found.")

if searched_id:
    try:
        book = client.get_book_by_id(book_id=book_id)
    except LibraryApiError as e:
        st.error(e.reason)
    else:
        st.dataframe([
            {
                "Title": book.title,
                "Authors": book.authors,
                "ISBN": book.isbn,
                "Available": book.status == "available",
            }
        ])
