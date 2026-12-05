# Write your MySQL query statement below
SELECT product_name, year, price
FROM SALES S
LEFT JOIN PRODUCT P ON s.product_id=p.product_id;