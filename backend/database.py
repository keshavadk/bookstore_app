# database.py
import sqlite3
import os

def init_db():
    
    BASE_DIR = os.path.dirname(os.path.dirname(__file__))  # project root
    DB_PATH = os.path.join(BASE_DIR, "bookstore.db")

    conn = sqlite3.connect(DB_PATH)

    cur = conn.cursor()

    # Authors
    cur.execute("""
    CREATE TABLE IF NOT EXISTS authors (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL
    )
    """)

    # Books
    cur.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author_id INTEGER,
        price REAL,
        FOREIGN KEY(author_id) REFERENCES authors(id)
    )
    """)

    # Categories
    cur.execute("""
    CREATE TABLE IF NOT EXISTS categories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL
    )
    """)

    # Book-Category Mapping (Many-to-Many)
    cur.execute("""
    CREATE TABLE IF NOT EXISTS book_categories (
        book_id INTEGER,
        category_id INTEGER,
        FOREIGN KEY(book_id) REFERENCES books(id),
        FOREIGN KEY(category_id) REFERENCES categories(id)
    )
    """)

    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
