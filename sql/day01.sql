-- 1757 Recyclable and Low Fat Products
SELECT product_id
FROM products
WHERE low_fats = 'Y' AND recyclable = 'Y';

-- 584 Find Customer Referee (NULL trap)
SELECT name
FROM customer
WHERE referee_id != 2 OR referee_id IS NULL;

-- 595 Big Countries
SELECT name, population, area
FROM World
WHERE area >= 3000000 OR population >= 25000000;

-- 183 Customers Who Never Order (anti-join; needed help)
SELECT c.name AS Customers
FROM customers c
LEFT JOIN orders o
ON c.id = o.customerId
WHERE o.customerId IS NULL;

-- 1148 Article Views I
SELECT DISTINCT author_id AS id
FROM Views
WHERE author_id = viewer_id
ORDER BY author_id ASC;