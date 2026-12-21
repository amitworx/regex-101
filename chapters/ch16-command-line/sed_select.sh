# -n stops automatic printing; p prints matching lines (like grep).
sed -n '/ERROR/p' server.log | cut -c1-40
echo '---'
# Delete lines that match, and transform the rest.
sed -E '/INFO|info/d; s/^[0-9-]+ //' server.log
