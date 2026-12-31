import os

import streamlit as st
from dotenv import load_dotenv

from api_client import LibraryClient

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
    response = client.post_book(
        title=add_book_title,
        authors=add_book_author,
        isbn=add_book_isbn
    )
    st.markdown(f"The status of adding a book: {response.status_code}")

if searched:
    response = client.search_book(
        query=book_title
    )

    if response.status_code == 200:
        books = response.json()
        if books:
            st.dataframe(books)
        else:
            st.info("No books found.")
    else:
        st.error(f"Search failed: {response.status_code}")

if searched_id:
    response = client.get_book_by_id(book_id=book_id)
    if response.status_code == 200:
        st.dataframe(response.json())
    elif response.status_code == 404:
        st.error(f"No book found with id {book_id}")
    else:
        st.error(f"Search failed: {response.status_code}")
