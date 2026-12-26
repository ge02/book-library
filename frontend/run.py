import streamlit as st
import pandas as pd
import numpy as np


st.title("First page")
book_name = st.text_input(label="What book are you looking for?", type="search", placeholder="e.g. Harry Potter and the philosopher's stone")
st.button(label="Search")