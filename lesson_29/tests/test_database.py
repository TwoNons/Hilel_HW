
import pytest
import allure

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


@allure.feature("Database")
@allure.story("Database connection")
def test_database_connection():

    with allure.step("Установить соединение с базой данных"):
        connection = get_connection()

    try:
        with allure.step("Выполнить SQL-запрос SELECT 1"):
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
                result = cursor.fetchone()[0]

        with allure.step("Проверить результат выполнения запроса"):
            assert result == 1

    finally:
        with allure.step("Закрыть соединение с базой данных"):
            connection.close()


@allure.feature("Database")
@allure.story("Category CRUD operations")
def test_category_insert_select_update_delete():
    category_id = 9001

    with allure.step("Удалить категорию, если она осталась от предыдущего запуска"):
        delete_category(category_id)

    with allure.step("Создать новую категорию"):
        add_category(category_id, "Test category")

    with allure.step("Проверить наличие созданной категории"):
        categories = get_categories()
        assert (category_id, "Test category") in categories

    with allure.step("Обновить название категории"):
        changed_rows = update_category(category_id, "Updated test category")
        assert changed_rows == 1

    with allure.step("Проверить обновлённое название категории"):
        categories = get_categories()
        assert (category_id, "Updated test category") in categories

    with allure.step("Удалить категорию"):
        deleted_rows = delete_category(category_id)
        assert deleted_rows == 1

    with allure.step("Проверить отсутствие удалённой категории"):
        categories = get_categories()
        assert (category_id, "Updated test category") not in categories


@allure.feature("Database")
@allure.story("Product CRUD operations")
def test_product_insert_select_update_delete():
    category_id = 9002
    product_id = 9002

    with allure.step("Удалить тестовые данные, если они остались от предыдущего запуска"):
        delete_product(product_id)
        delete_category(category_id)

    with allure.step("Создать тестовую категорию"):
        add_category(category_id, "Product test category")

    with allure.step("Создать тестовый продукт"):
        add_product(
            product_id,
            category_id,
            "Test product",
            "Created by pytest",
            12.50,
        )

    with allure.step("Проверить наличие созданного продукта"):
        products = get_products()
        assert any(
            row[0] == product_id and row[2] == "Test product"
            for row in products
        )

    with allure.step("Обновить название и цену продукта"):
        changed_rows = update_product(
            product_id,
            "Updated test product",
            15.75,
        )
        assert changed_rows == 1

    with allure.step("Проверить обновлённые данные продукта"):
        products = get_products()
        assert any(
            row[0] == product_id
            and row[2] == "Updated test product"
            and float(row[4]) == 15.75
            for row in products
        )

    with allure.step("Удалить тестовый продукт"):
        deleted_rows = delete_product(product_id)
        assert deleted_rows == 1

    with allure.step("Удалить тестовую категорию"):
        delete_category(category_id)

    with allure.step("Проверить отсутствие удалённого продукта"):
        products = get_products()
        assert not any(row[0] == product_id for row in products)


@allure.feature("Database")
@allure.story("Seed data validation")
def test_select_returns_existing_seed_data():

    with allure.step("Получить список категорий"):
        categories = get_categories()

    with allure.step("Получить список продуктов"):
        products = get_products()

    with allure.step("Проверить количество категорий"):
        assert len(categories) >= 6

    with allure.step("Проверить количество продуктов"):
        assert len(products) >= 10
