# -o prints only the matched part. -E turns on extended syntax (+, ?, |, {}, groups).
grep -oE '[0-9]+ms' server.log | head -3
echo '---'
grep -oE '[[:alnum:]._]+@[[:alnum:].]+' server.log    # POSIX classes
echo '---'
grep -E 'ERROR|WARN' server.log | wc -l
