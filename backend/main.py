# main.py
from fastapi import FastAPI
import sqlite3

app = FastAPI()

def get_books_by_author(author_name: str):
    conn = sqlite3.connect("bookstore.db")
    cur = conn.cursor()

    cur.execute("""
        SELECT b.id, b.title, b.price, a.name, c.name
        FROM books b
        JOIN authors a ON b.author_id = a.id
        LEFT JOIN book_categories bc ON b.id = bc.book_id
        LEFT JOIN categories c ON bc.category_id = c.id
        WHERE a.name = ?
    """, (author_name,))

    rows = cur.fetchall()
    conn.close()

    # Build nested JSON
    books = {}
    for book_id, title, price, author, category in rows:
        if book_id not in books:
            books[book_id] = {
                "title": title,
                "price": price,
                "author": author,
                "categories": []
            }
        if category:
            books[book_id]["categories"].append(category)

    return {"author": author_name, "books": list(books.values())}

@app.get("/books/author/{author_name}")
def books_by_author(author_name: str):
    return get_books_by_author(author_name)
