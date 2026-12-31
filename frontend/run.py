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
book_name = st.text_input(label="What book are you looking for?", type="search", placeholder="e.g. Harry Potter and the philosopher's stone")
st.button(label="Search")

st.markdown("Adding books:")
with st.form("add_book_form"):
    add_book_title = st.text_input(label="Add book title")
    add_book_author = st.text_input(label="Add book author")
    add_book_isbn = st.text_input(label="Add book ISBN (optional)")
    submitted = st.form_submit_button(label="Add book")

if submitted:
    response = client.post_book(
        title=add_book_title,
        authors=add_book_author,
        isbn=add_book_isbn
    )
    st.markdown(f"The status of adding a book: {response.status_code}")
