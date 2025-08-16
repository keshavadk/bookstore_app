# insert_dummy_data.py
import sqlite3

def insert_dummy_data():
    conn = sqlite3.connect("bookstore.db")
    cur = conn.cursor()

    # Insert Authors
    cur.executemany("INSERT INTO authors (name) VALUES (?)", [
        ("J.K. Rowling",),
        ("George R.R. Martin",),
        ("J.R.R. Tolkien",)
    ])

    # Insert Books
    cur.executemany("INSERT INTO books (title, author_id, price) VALUES (?, ?, ?)", [
        ("Harry Potter and the Philosopher's Stone", 1, 29.99),
        ("Harry Potter and the Chamber of Secrets", 1, 34.99),
        ("A Game of Thrones", 2, 39.99),
        ("The Hobbit", 3, 25.50),
        ("The Lord of the Rings", 3, 59.99)
    ])

    # Insert Categories
    cur.executemany("INSERT INTO categories (name) VALUES (?)", [
        ("Fantasy",),
        ("Adventure",),
        ("Drama",),
        ("Epic",)
    ])

    # Book-Category Mapping
    cur.executemany("INSERT INTO book_categories (book_id, category_id) VALUES (?, ?)", [
        (1, 1),  # HP1 -> Fantasy
        (1, 2),  # HP1 -> Adventure
        (2, 1),  # HP2 -> Fantasy
        (3, 1),  # GoT -> Fantasy
        (3, 3),  # GoT -> Drama
        (4, 1),  # The Hobbit -> Fantasy
        (4, 2),  # The Hobbit -> Adventure
        (5, 1),  # LOTR -> Fantasy
        (5, 2),  # LOTR -> Adventure
        (5, 4),  # LOTR -> Epic
    ])

    conn.commit()
    conn.close()
    print("✅ Dummy data inserted successfully!")

if __name__ == "__main__":
    insert_dummy_data()
