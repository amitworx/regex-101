# -P uses PCRE2: \d, lazy quantifiers, lookaround and \K all work.
grep -oP '(?<=order=)\d+' server.log
echo '---'
grep -oP 'user=\K\S+' server.log      # \K: "forget what matched so far"
echo '---'
grep -wF '[web]' server.log | wc -l    # -F fixed string (no regex), -w whole word
