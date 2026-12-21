import re

# Dangerous shapes, and safe rewrites that match the same strings.
pairs = [
    (r"^(a+)+$", r"^a+$"),                 # nested quantifiers
    (r"^(a|a)*$", r"^a*$"),                # alternatives that overlap
    (r"^(\w|\d)+$", r"^\w+$"),             # \d is already inside \w
    (r"^\d+\d+x$", r"^\d{2,}x$"),          # adjacent quantifiers that overlap
    (r"^(.*,)*end$", r"^(?:[^,]*,)*end$"), # .* can also eat the commas
]

for bad, good in pairs:
    same = all(bool(re.match(bad, s)) == bool(re.match(good, s))
               for s in ["", "a", "aaaa", "12x", "123x", "a,b,end", "end", "a,b"])
    print(f"{bad:14} -> {good:18} same answers on samples: {same}")
