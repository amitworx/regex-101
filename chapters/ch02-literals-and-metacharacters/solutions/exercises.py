"""Chapter 2 exercise solutions. Run this file: it checks itself."""
import re

# 1. Match the price "$4.50" exactly.
assert re.findall(r"\$4\.50", "Tea $4.50, cake $4250, juice $4.50") == ["$4.50", "$4.50"]

# 2. Match the literal text "1+1=2".
assert re.search(r"1\+1=2", "Math: 1+1=2 and 11=2").group() == "1+1=2"

# 3. Match a Windows path segment C:\Users
assert re.search(r"C:\\Users", r"Path: C:\Users\ada").group() == "C:\\Users"

# 4. Find "file.txt" but not "fileXtxt".
assert re.findall(r"file\.txt", "file.txt fileXtxt file.txt") == ["file.txt", "file.txt"]

# 5. Search safely for user input.
term = "(a+b)*c"
assert re.search(re.escape(term), "solve (a+b)*c today").group() == term

print("All checks passed.")
