# One-line reports: which areas had errors, and which users appear?
echo 'Errors per area:'
grep -E ' ERROR ' server.log | grep -oE '\[[a-z]+\]' | sort | uniq -c
echo 'Users seen:'
grep -oP 'user=\K[^ ]+' server.log | sed -E 's/@.*//' | sort -u
echo 'Slowest request:'
grep -oE '[A-Z]+ /[^ ]+ [0-9]{3} [0-9]+ms' server.log | sort -t' ' -k4 -n | tail -1
