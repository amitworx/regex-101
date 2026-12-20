import re

lines = ["cat food", "hot dog", "catdog", "dog", "cat"]

# | splits the WHOLE pattern: "^cat" OR "dog$"
print([s for s in lines if re.search(r"^cat|dog$", s)])

# A group limits the choice: start, then (cat or dog), then end
print([s for s in lines if re.search(r"^(?:cat|dog)$", s)])
