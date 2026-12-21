import subprocess
import sys

# Since Python 3.12, a non-raw pattern with "\d" triggers a SyntaxWarning.
code = 'import re\nprint(re.findall("\\d+", "a1b22"))'
result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
print(result.stdout.strip())                          # it still works today...
print("SyntaxWarning" in result.stderr, "invalid escape sequence" in result.stderr)
