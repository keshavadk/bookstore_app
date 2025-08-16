# app.py
import streamlit as st
import requests
import json

st.title("📚 Bookstore Dashboard")

author = st.text_input("Enter Author Name:")

if st.button("Search Books"):
    if author:
        response = requests.get(f"http://127.0.0.1:8000/books/author/{author}")
        if response.status_code == 200:
            data = response.json()
            st.subheader("JSON Response:")
            st.json(data)  # pretty print JSON

            st.subheader("Books Table:")
            books = data.get("books", [])
            if books:
                st.table(books)
            else:
                st.warning("No books found.")
        else:
            st.error("Error fetching data from API")
