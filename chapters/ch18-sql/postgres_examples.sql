-- PostgreSQL: operators
SELECT name FROM customers WHERE email ~ '@example\.(com|org)$';     -- case-sensitive match
SELECT name FROM customers WHERE email ~* '@example\.com$';          -- case-insensitive
SELECT name FROM customers WHERE postcode !~ '[A-Z]';                -- does NOT match

-- PostgreSQL: functions
SELECT regexp_replace(phone, '\D', '', 'g') FROM customers;          -- 'g' = every match
SELECT (regexp_match(email, '^([^@]+)@(.+)$'))[2] AS domain FROM customers;
SELECT regexp_count(name, '[aeiou]', 1, 'i') FROM customers;         -- PostgreSQL 15+
SELECT regexp_substr(phone, '\d{4}$') FROM customers;                -- PostgreSQL 15+
SELECT * FROM regexp_split_to_table('a, b;c', '[,;]\s*');             -- one row per piece
