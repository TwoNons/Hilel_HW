from app.database import get_categories, get_products, get_connection
from contextlib import closing

def main():
    with closing(get_connection()) as connection:
        with connection.cursor() as cursor:
            cursor.execute("SELECT version()")
            print("Connected to:", cursor.fetchone()[0])

    print("\nCategories:")
    for category in get_categories():
        print(category)

    print("\nProducts:")
    for product in get_products():
        print(product)

if __name__ == "__main__":
    main()
