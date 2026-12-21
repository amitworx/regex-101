# Basic syntax (the default): + is a plain character unless escaped as \+
echo 'aaa a+' | grep -o 'a+'
echo '---'
echo 'aaa a+' | grep -o 'a\+'      # GNU extension: \+ means "one or more" in BRE
echo '---'
echo 'aaa a+' | grep -oE 'a+'      # -E: + means "one or more", no backslash
