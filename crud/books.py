from random import choice

from core.db import execute_query
from crud.category import show_all_categories


def add_book():
    if show_all_categories() is None:
        return None
    category_id = input("Enter category id: ")
    # check this id is existing or not

    name = input("Enter book name: ")
    author = input("Enter book author: ")
    note = input("Enter note: ")
    status = input("Enter book status(done,ongoing,new): ")
    query = "INSERT INTO books (category_id, name, author, note, status) VALUES (%s, %s, %s, %s, %s)"
    params = (category_id, name, author, note, status,)
    if execute_query(query=query, params=params):
        print("Books is added")
        return None
    else:
        print("Something getting wrong, please try again later")
        return True


def delete_book():
    book_id = input("Enter book id to delete")
    query = "Delete from books where id = %s"
    result = execute_query(query, params=(book_id,))
    if result:
        print("Book deleted!")
    else:
        print("Something went wrong")


def search_book():
    print(" Search by: 1. Name  2.Author  3.Category ")
    choice = input("Enter your choice: ")
    if choice=="1":
        search_term=input("Enter book name: ")
        query = "SELECT * FROM books WHERE name ILIKE %s"
        params = (f"%{search_term}%",)
    elif choice == "2":
        search_term = input("Enter author name: ")
        query = "SELECT * FROM books WHERE author ILIKE %s"
        params = (f"%{search_term}%",)
    elif choice == "3":
        search_term = input("Enter category: ")
        query = """
                SELECT b.* \
                FROM books b \
                         JOIN category c ON b.category_id = c.id
                WHERE c.title ILIKE %s \
                """
        params = (f"%{search_term}%",)
    else:
        print("Invalid choice!")
        return
    results = execute_query(query, params=params, fetch="all")
    if results:
        print("\nSearch Results:")
        print("-" * 80)
        for book in results:
            print(f"ID: {book['id']}")
            print(f"Name: {book['name']}")
            print(f"Author: {book['author']}")
            print(f"Note: {book['note']}")
            print(f"Status: {book['status']}")
            print(f"Created: {book['created_at']}")
            print("-" * 80)
    else:
        print("No books found!")

    results = execute_query(query, params=params, fetch="all")


def show_all_books():
    query = """
            SELECT b.id, b.name, b.author, b.note, b.status, b.created_at, c.title as category
            FROM books b
                     LEFT JOIN category c ON b.category_id = c.id
            ORDER BY b.created_at DESC \
            """
    results = execute_query(query, params=(), fetch="all")

    if results:
        print("\nAll Books:")
        print("-" * 100)
        for book in results:
            print(f"ID: {book['id']} | Name: {book['name']} | Author: {book['author'] or 'N/A'}")
            print(f"Category: {book['category'] or 'N/A'} | Status: {book['status']}")
            print(f"Note: {book['note'] or 'N/A'}")
            print(f"Created: {book['created_at']}")
            print("-" * 100)
    else:
        print("No books in the library!")
