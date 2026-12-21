-- PostgreSQL: replace, extract, count
SELECT name,
       regexp_replace(phone, '\D', '', 'g')         AS digits,     -- 'g' = every match
       (regexp_match(email, '^[^@]+@(.+)$'))[1]     AS domain,     -- groups come back as an array
       regexp_count(name, '[aeiou]', 1, 'i')        AS vowels      -- PostgreSQL 15+
FROM customers ORDER BY id;

-- Without 'g', regexp_replace changes only the FIRST match.
SELECT regexp_replace('a-b-c', '-', '+') AS first_only, regexp_replace('a-b-c', '-', '+', 'g') AS every;

-- One row per piece.
SELECT * FROM regexp_split_to_table('red, green;blue', '[,;]\s*') AS colour;
