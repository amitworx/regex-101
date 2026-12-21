# s/pattern/replacement/flags   (g = every match on the line)
echo 'cat catalog cat' | sed 's/cat/dog/'
echo 'cat catalog cat' | sed 's/cat/dog/g'
echo 'cat catalog cat' | sed -E 's/\bcat\b/dog/g'      # GNU sed knows \b
echo '---'
# & is the whole match; \1 is group 1. -E for extended syntax.
echo '2026-12-21' | sed -E 's/([0-9]{4})-([0-9]{2})-([0-9]{2})/\3\/\2\/\1/'
echo 'price 42' | sed -E 's/[0-9]+/[&]/'
echo '---'
# Use another delimiter when the pattern has slashes.
echo '/usr/local/bin' | sed 's|/usr/local|/opt|'
