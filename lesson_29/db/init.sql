CREATE TABLE categories (
    categoryid INTEGER PRIMARY KEY,
    categoryname VARCHAR NOT NULL
);

CREATE TABLE products (
    productid INTEGER PRIMARY KEY,
    categoryid INTEGER,
    name VARCHAR NOT NULL,
    description VARCHAR,
    price_uah NUMERIC,
    CONSTRAINT products_categoryid_fkey
        FOREIGN KEY (categoryid)
        REFERENCES categories (categoryid)
);

INSERT INTO categories (categoryid, categoryname) VALUES
    (1, 'Fruits'),
    (2, 'Vegetables'),
    (3, 'Meat'),
    (4, 'Dairy'),
    (5, 'Bakery'),
    (6, 'Beverages');

INSERT INTO products (productid, categoryid, name, description, price_uah) VALUES
    (1, 1, 'Banana', NULL, 69.90),
    (2, 1, 'Apple', NULL, 42.50),
    (3, 1, 'Orange', NULL, 59.90),
    (4, 2, 'Potato', NULL, 15.00),
    (5, 2, 'Tomato', NULL, 75.50),
    (6, 2, 'Carrot', NULL, 32.00),
    (7, 3, 'Chicken breast', NULL, 189.00),
    (8, 3, 'Pork', NULL, 245.00),
    (9, 3, 'Beef', NULL, 320.00),
    (10, 4, 'Milk', NULL, 45.00);
