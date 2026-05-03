SELECT product,
       brand
FROM products as p
RIGHT JOIN brands as b on p.brand_id = b.id;

SELECT product,
       brand_id,
       brand
FROM products
LEFT JOIN brands on products.brand_id = brands.id
ORDER BY brand_id is not NULL desc;

SELECT product,
       brand_id,
       brand
FROM products
         LEFT JOIN brands on products.brand_id = brands.id
WHERE brand_id is NULL;

SELECT brand_id,
       brand,
       category,
       product
FROM products
INNER JOIN  brands on products.brand_id = brands.id
INNER JOIN categories on  products.category_id = categories.id
ORDER BY brand_id;

CREATE TABLE ranks(
    id SERIAL PRIMARY KEY,
    rank VARCHAR(50) NOT NULL
);

CREATE TABLE suits(
    id SERIAL PRIMARY KEY,
    suit VARCHAR(50) NOT NULL
);

INSERT INTO ranks (rank) values ('2'), ('3'), ('4'), ('5'),
                                ('6'), ('7'), ('8'), ('9'),
                                ('10'), ('J'), ('Q'), ('K'), ('A');
INSERT INTO suits (suit) values ('♠️'), ('♥️'), ('♦️'), ('♣️');

SELECT suit, rank FROM suits CROSS JOIN ranks ORDER BY rank;