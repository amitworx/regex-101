import subprocess
import sys

# Run each test in a separate process so we can stop it after 2 seconds.
CODE = "import re, sys; re.match(r'^(\\w+)+!$', 'a' * int(sys.argv[1]) + '?')"

for n in [10, 16, 40]:
    try:
        subprocess.run([sys.executable, "-c", CODE, str(n)], timeout=2, check=True)
        print(f"n={n:<3} finished")
    except subprocess.TimeoutExpired:
        print(f"n={n:<3} still running after 2 seconds, stopped")
