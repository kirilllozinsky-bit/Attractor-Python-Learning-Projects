SELECT * FROM categories;

SELECT category, description FROM categories;

SELECT category as name, description FROM categories;

SELECT * FROM products;

SELECT
    product,
    price,
    price * 0.9 as discount_price,
    (price - price * 0.9) as discount,
    price * 0.1 as discount_v2
    FROM products
    ORDER BY  price desc, product limit 3;

SELECT category_id, brand_id, product
FROM products
WHERE brand_id = 1 and category_id = 3;

SELECT product,
       price,
       price * 0.9 as discount_price,
       (price - price * 0.9) as discount,
       price * 0.1 as discount_v2
FROM products
WHERE price >= 100 or (price * 0.9) > 80
ORDER BY  price desc, product;

SELECT * FROM categories
WHERE category ilike 'mo%';

SELECT product,
       price,
       price * 0.9 as discount_price,
       (price - price * 0.9) as discount,
       price * 0.1 as discount_v2
FROM products
WHERE price BETWEEN 150 and 200
ORDER BY  price desc, product;

SELECT DISTINCT category_id, brand_id
FROM products
WHERE brand_id is not NULL;

SELECT * FROM actions
-- WHERE action_date > '2017-02-25';
-- WHERE action_date between '2017-02-25' and '2017-03-30'
WHERE date_part('year', action_date) > 2015
ORDER BY action_date

UPDATE categories set category = 'HDDs' where id = 1;

UPDATE categories set category = 'HDD' where id = 1;