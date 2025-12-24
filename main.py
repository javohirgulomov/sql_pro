from crud.books import add_book, delete_book, search_book, show_all_books
from crud.category import add_category, show_all_categories
from core.db import execute_query
from core.tables import category, books



def main():
    print("""
    1. Add category
    2. Delete category
    3. Show all category
    4. Show all books
    5. Add book
    6. Delete book
    7. Search book | name, author, note, category
    8. Exit
    """)
    option = input("Enter your option: ")
    if option == "1":
        add_category()
    elif option == "2":
        pass
    elif option == "3":
        show_all_categories()
    elif option == "4":
        show_all_books()
    elif option == "5":
        add_book()
    elif option == "6":
        delete_book()
    elif option == "7":
        search_book()
    elif option == "8":
        print("Goodbye")
        return None
    else:
        print("Invalid option")
    return main()


if __name__ == '__main__':
    execute_query(category)
    execute_query(books)
    main()