SELECT * FROM products WHERE price > 150;

CREATE INDEX price_index ON products(price);

SELECT action_date,
       qty * price AS total,

       CASE
           WHEN (qty * price) <= 2500 THEN 'Small Price'
           WHEN (qty * price) BETWEEN 2501 AND 5000 THEN 'Medium Price'
       ELSE
           'Big Price'
       END

FROM actions AS a
ORDER BY action_date