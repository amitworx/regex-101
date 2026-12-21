-- Sample data for Chapter 18, loaded into both PostgreSQL and MySQL when the containers start.
CREATE TABLE customers (
    id       INTEGER PRIMARY KEY,
    name     VARCHAR(100),
    email    VARCHAR(100),
    phone    VARCHAR(30),
    postcode VARCHAR(20)
);
INSERT INTO customers VALUES
    (1, 'Ada Lovelace', 'ada@example.com', '+44 20 7946 0958', 'SW1A 1AA'),
    (2, 'Alan Turing', 'alan.turing@example.org', '020-7946-0018', 'M1 1AE'),
    (3, 'Grace Hopper', 'grace@navy', '(555) 867-5309', '10001'),
    (4, 'Linus T.', 'LINUS@EXAMPLE.COM', '555 0199', '94105-1234'),
    (5, 'Margaret Hamilton', 'margaret@example.com', '', 'EC1A 1BB');
