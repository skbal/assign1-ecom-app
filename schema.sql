DROP TABLE IF EXISTS products;

CREATE TABLE products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    description TEXT,
    price REAL,
    image TEXT
);

INSERT INTO products (name, description, price, image) VALUES
('T-shirt', 'Comfortable cotton T-shirt', 19.99, 'tshirt.jpg'),
('Sneakers', 'Stylish running shoes', 49.99, 'sneakers.jpg'),
('Backpack', 'Durable travel backpack', 39.99, 'backpack.jpg');
