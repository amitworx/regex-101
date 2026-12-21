-- MySQL 8.0+: backslashes are doubled inside string literals
SELECT name FROM customers WHERE email REGEXP '@example\\.(com|org)$' ORDER BY id;

-- REGEXP_LIKE with 'c' makes the match case-sensitive
SELECT name FROM customers WHERE REGEXP_LIKE(email, '@example\\.com$', 'c') ORDER BY id;

SELECT name,
       REGEXP_REPLACE(phone, '[^0-9]', '')   AS digits,   -- replaces EVERY match
       REGEXP_SUBSTR(email, '[^@]+$')        AS domain,
       REGEXP_INSTR(phone, '[0-9]{4}')       AS first_4_digits_at
FROM customers ORDER BY id;
