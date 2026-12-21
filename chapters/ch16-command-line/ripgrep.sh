# requires: rg
# ripgrep (rg) is a fast grep with Rust's regex engine: \d and friends work by default.
rg -N 'ERROR' server.log
echo '---'
rg -o -N '\d+ms' server.log | sort -n | tail -1
echo '---'
# -r rewrites the output using groups. Write ${1}, not $1, when a letter follows.
rg -N -o '(\d{2}):(\d{2}):\d{2} (\w+)' -r '$3 at ${1}h${2}' server.log | head -3
