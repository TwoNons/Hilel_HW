import os
from contextlib import closing

import psycopg2

def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_NAME", "ht_sql_docker"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", "postgres123"),
    )

def add_category(category_id, category_name):
    with closing(get_connection()) as connection:
        with connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO categories (categoryid, categoryname)
                    VALUES (%s, %s)
                    """,
                    (category_id, category_name),
                )

def get_categories():
    with closing(get_connection()) as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT categoryid, categoryname FROM categories ORDER BY categoryid"
            )
            return cursor.fetchall()

def update_category(category_id, new_name):
    with closing(get_connection()) as connection:
        with connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    "UPDATE categories SET categoryname = %s WHERE categoryid = %s",
                    (new_name, category_id),
                )
                return cursor.rowcount

def delete_category(category_id):
    with closing(get_connection()) as connection:
        with connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM categories WHERE categoryid = %s",
                    (category_id,),
                )
                return cursor.rowcount

def add_product(product_id, category_id, name, description=None, price_uah=None):
    with closing(get_connection()) as connection:
        with connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO products
                        (productid, categoryid, name, description, price_uah)
                    VALUES (%s, %s, %s, %s, %s)
                    """,
                    (product_id, category_id, name, description, price_uah),
                )

def get_products():
    with closing(get_connection()) as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT productid, categoryid, name, description, price_uah
                FROM products
                ORDER BY productid
                """
            )
            return cursor.fetchall()

def update_product(product_id, new_name, new_price):
    with closing(get_connection()) as connection:
        with connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    UPDATE products
                    SET name = %s, price_uah = %s
                    WHERE productid = %s
                    """,
                    (new_name, new_price, product_id),
                )
                return cursor.rowcount

def delete_product(product_id):
    with closing(get_connection()) as connection:
        with connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM products WHERE productid = %s",
                    (product_id,),
                )
                return cursor.rowcount