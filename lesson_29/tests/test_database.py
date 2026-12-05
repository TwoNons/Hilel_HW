import pytest

from app.database import (
    get_connection,
    add_category,
    get_categories,
    update_category,
    delete_category,
    add_product,
    get_products,
    update_product,
    delete_product,
)

def test_database_connection():
    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            result = cursor.fetchone()[0]
        assert result == 1
    finally:
        connection.close()

def test_category_insert_select_update_delete():
    category_id = 9001

    delete_category(category_id)

    add_category(category_id, "Test category")

    categories = get_categories()
    assert (category_id, "Test category") in categories

    changed_rows = update_category(category_id, "Updated test category")
    assert changed_rows == 1

    categories = get_categories()
    assert (category_id, "Updated test category") in categories

    deleted_rows = delete_category(category_id)
    assert deleted_rows == 1

    categories = get_categories()
    assert (category_id, "Updated test category") not in categories

def test_product_insert_select_update_delete():
    category_id = 9002
    product_id = 9002

    delete_product(product_id)
    delete_category(category_id)

    add_category(category_id, "Product test category")
    add_product(
        product_id,
        category_id,
        "Test product",
        "Created by pytest",
        12.50,
    )

    products = get_products()
    assert any(
        row[0] == product_id and row[2] == "Test product"
        for row in products
    )

    changed_rows = update_product(product_id, "Updated test product", 15.75)
    assert changed_rows == 1

    products = get_products()
    assert any(
        row[0] == product_id
        and row[2] == "Updated test product"
        and float(row[4]) == 15.75
        for row in products
    )

    deleted_rows = delete_product(product_id)
    assert deleted_rows == 1

    delete_category(category_id)

    products = get_products()
    assert not any(row[0] == product_id for row in products)

def test_select_returns_existing_seed_data():
    categories = get_categories()
    products = get_products()

    assert len(categories) >= 6
    assert len(products) >= 10
