cd "$(dirname "$0")/.."
set -e
# 1. Count lines with a 5xx status code.
[ "$(grep -cE ' 5[0-9]{2} ' server.log)" = 1 ]
# 2. Print only the times (HH:MM:SS).
[ "$(grep -oE '[0-9]{2}:[0-9]{2}:[0-9]{2}' server.log | head -1)" = "09:15:02" ]
# 3. Replace every email address with [email].
[ "$(sed -E 's/[[:alnum:]._]+@[[:alnum:].]+/[email]/g' server.log | grep -c '\[email\]')" = 2 ]
# 4. Print the level and the message of WARN lines with awk.
[ "$(awk '$3 == "WARN" { print $3, $5, $6 }' server.log)" = "WARN slow query" ]
echo "All checks passed."
