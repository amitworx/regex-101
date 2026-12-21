line = "2026-12-21 ERROR [db] connection lost"

# Each of these is simpler, faster and clearer than the regex version in the comment.
print("ERROR" in line)                      # re.search(r"ERROR", line)
print(line.startswith("2026-"))             # re.match(r"2026-", line)
print(line.split(" ", 2)[2])                # re.split(r" ", line, maxsplit=2)[2]
print(line.removeprefix("2026-12-21 "))     # re.sub(r"^2026-12-21 ", "", line)
print("  padded  ".strip())                 # re.sub(r"^\s+|\s+$", "", s)
print("a-b_c".translate(str.maketrans("-_", "  ")))  # re.sub(r"[-_]", " ", s)
