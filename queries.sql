-- Total orders
SELECT COUNT(*) AS orders FROM orders;
-- Delivered revenue
SELECT SUM(amount) AS revenue FROM orders WHERE status = 'Delivered';
-- Monthly delivered revenue
SELECT substr(order_date,1,7) AS month, SUM(amount) AS revenue FROM orders WHERE status='Delivered' GROUP BY month ORDER BY month;
-- Revenue by category
SELECT p.category, SUM(o.amount) AS revenue FROM orders o JOIN products p USING(product) WHERE o.status='Delivered' GROUP BY p.category ORDER BY revenue DESC;
-- Revenue by city
SELECT c.city, SUM(o.amount) AS revenue FROM orders o JOIN customers c USING(customer_id) WHERE o.status='Delivered' GROUP BY c.city ORDER BY revenue DESC;
-- Top 5 products by units
SELECT product, SUM(quantity) AS units FROM orders WHERE status='Delivered' GROUP BY product ORDER BY units DESC LIMIT 5;
-- Top 5 customers
SELECT customer_id, SUM(amount) AS spent FROM orders WHERE status='Delivered' GROUP BY customer_id ORDER BY spent DESC LIMIT 5;
-- Orders by status
SELECT status, COUNT(*) AS orders FROM orders GROUP BY status;
-- Average order value
SELECT ROUND(AVG(amount),2) AS avg_value FROM orders WHERE status='Delivered';
-- Repeat customers
SELECT COUNT(*) AS repeat_customers FROM (SELECT customer_id FROM orders GROUP BY customer_id HAVING COUNT(*)>1);
-- Check: invalid values (expect 0)
SELECT COUNT(*) AS invalid FROM orders WHERE quantity<=0 OR unit_price<=0 OR order_date IS NULL;
-- Check: wrong amounts (expect 0)
SELECT COUNT(*) AS wrong_amounts FROM orders WHERE amount <> quantity*unit_price;
-- Check: orders without a customer (expect 0)
SELECT COUNT(*) AS orphans FROM orders o LEFT JOIN customers c USING(customer_id) WHERE c.customer_id IS NULL;
