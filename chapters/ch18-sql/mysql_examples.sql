-- MySQL 8.0+ (ICU regex engine)
SELECT name FROM customers WHERE email REGEXP '@example\\.(com|org)$';   -- backslash doubled in a string
SELECT name FROM customers WHERE REGEXP_LIKE(email, '@example\\.com$', 'c'); -- 'c' = case-sensitive
SELECT REGEXP_REPLACE(phone, '[^0-9]', '') FROM customers;
SELECT REGEXP_SUBSTR(email, '[^@]+$') AS domain FROM customers;
SELECT REGEXP_INSTR(phone, '[0-9]{4}') FROM customers;
