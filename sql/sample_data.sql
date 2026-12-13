
USE shoplytics;

INSERT INTO customers
(customer_name, email, city, registration_date)
VALUES
('Rahul', 'rahul@gmail.com', 'Kolkata', '2026-01-10'),
('Priya', 'priya@gmail.com', 'Delhi', '2026-02-15'),
('Amit', 'amit@gmail.com', 'Mumbai', '2026-03-20'),
('Sneha', 'sneha@gmail.com', 'Kolkata', '2026-04-05'),
('Arjun', 'arjun@gmail.com', 'Bengaluru', '2026-05-12');

INSERT INTO products
(product_name, category, price, stock)
VALUES
('Laptop', 'Electronics', 55000, 20),
('Headphones', 'Electronics', 1500, 50),
('T-Shirt', 'Fashion', 799, 100),
('Shoes', 'Fashion', 1999, 40),
('Smartphone', 'Electronics', 25000, 30);

INSERT INTO orders
(customer_id, order_date, order_status)
VALUES
(1, '2026-06-01', 'Delivered'),
(2, '2026-06-02', 'Delivered'),
(3, '2026-06-03', 'Pending'),
(4, '2026-06-04', 'Delivered'),
(1, '2026-06-05', 'Shipped');

INSERT INTO order_items
(order_id, product_id, quantity, unit_price)
VALUES
(1, 1, 1, 55000),
(1, 2, 2, 1500),
(2, 3, 2, 799),
(3, 5, 1, 25000),
(4, 4, 1, 1999),
(5, 2, 1, 1500);

INSERT INTO payments
(order_id, payment_date, amount, payment_method, payment_status)
VALUES
(1, '2026-06-01', 58000, 'UPI', 'Paid'),
(2, '2026-06-02', 1598, 'Card', 'Paid'),
(3, '2026-06-03', 25000, 'UPI', 'Pending'),
(4, '2026-06-04', 1999, 'Card', 'Paid'),
(5, '2026-06-05', 1500, 'UPI', 'Paid');
