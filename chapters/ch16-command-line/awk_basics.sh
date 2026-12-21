# awk splits lines into fields $1 $2 ...; /re/ selects lines.
awk '/ERROR/ { print $2, $4 }' server.log
echo '---'
# ~ tests one field against a regex.
awk '$3 ~ /^(WARN|ERROR)$/ { n++ } END { print n, "problems" }' server.log
echo '---'
# Sum all durations: gsub removes "ms" from the last field.
awk '$NF ~ /ms$/ { gsub(/ms/, "", $NF); total += $NF } END { print total "ms" }' server.log
