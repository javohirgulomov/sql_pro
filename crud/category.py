from core.db import execute_query


def add_category():
    title = input("Enter category title: ")
    # check if title exists or not
    query = "INSERT INTO category (title) VALUES (%s)"
    params = (title,)
    if execute_query(query=query, params=params):
        print("Category is added")
    else:
        print("Something getting wrong, try again!")


def delete_category():
    category_id = input("Enter category ID to delete: ")

    check_query = "SELECT COUNT(*) as count FROM books WHERE category_id = %s"
    result = execute_query(check_query, params=(category_id,), fetch="one")

    query = "DELETE FROM category WHERE id = %s"
    delete_result = execute_query(query, params=(category_id,))

    if delete_result:
        print("Category deleted successfully!")
    else:
        print("Something went wrong, try again!")


def show_all_categories():
    query = "SELECT * FROM category;"
    categories = execute_query(query=query, fetch="all")
    if categories:
        counter = 1
        for cat in categories:
            print(f"{counter}) {cat['id']}\t{cat['title']}")
            counter += 1
        return True

    else:
        print("No category")
        return None