# GNU grep -E uses the POSIX rule: the LONGEST match wins.
echo "JavaScript" | grep -oE 'Java|JavaScript'

# grep -P uses PCRE2, a backtracking engine: the FIRST alternative that works wins.
echo "JavaScript" | grep -oP 'Java|JavaScript'
