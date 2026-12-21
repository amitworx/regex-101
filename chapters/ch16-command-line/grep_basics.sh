grep 'ERROR' server.log            # lines containing ERROR
echo '---'
grep -i -c 'info' server.log       # -i ignore case, -c count matching lines
echo '---'
grep -n -v 'web' server.log        # -v lines that do NOT match, -n line numbers
