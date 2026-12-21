-- One backslash disappears inside a MySQL string, so 'a\.b' reaches the regex as a.b
SELECT 'axb' REGEXP 'a\.b'  AS one_backslash,
       'axb' REGEXP 'a\\.b' AS two_backslashes,
       'a.b' REGEXP 'a\\.b' AS two_on_real_dot;
