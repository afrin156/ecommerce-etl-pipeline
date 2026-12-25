CREATE TABLE customers (customer_id INTEGER PRIMARY KEY, city TEXT NOT NULL);
CREATE TABLE products (product TEXT PRIMARY KEY, category TEXT NOT NULL);
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    order_date TEXT NOT NULL,
    customer_id INTEGER NOT NULL REFERENCES customers,
    product TEXT NOT NULL REFERENCES products,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price REAL NOT NULL CHECK (unit_price > 0),
    amount REAL NOT NULL,
    status TEXT NOT NULL
);
