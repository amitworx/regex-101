-- PostgreSQL: ~ matches (case-sensitive), ~* ignores case, !~ means "does not match"
SELECT name FROM customers WHERE email ~ '@example\.(com|org)$' ORDER BY id;
SELECT name FROM customers WHERE email ~* '@example\.com$' ORDER BY id;
SELECT name FROM customers WHERE postcode !~ '[A-Z]' ORDER BY id;
