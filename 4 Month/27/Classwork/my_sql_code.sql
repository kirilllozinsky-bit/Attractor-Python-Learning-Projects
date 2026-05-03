CREATE database lesson2;

CREATE table categories(
    id serial primary key,
    name VARCHAR(45) NOT NULL
);

CREATE table products(
    id serial primary key,
    name VARCHAR(45) NOT NULL,
    category_id int NOT NULL,
    foreign key(category_id)
    references categories (id)
    on delete restrict
    on update cascade
)