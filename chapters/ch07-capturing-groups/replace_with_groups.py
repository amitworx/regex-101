import re

dates = "Start 2026-12-21, end 2027-01-05."

# Rearrange year-month-day into day/month/year.
print(re.sub(r"(\d{4})-(\d{2})-(\d{2})", r"\3/\2/\1", dates))

# The same with names, which reads much better.
named = r"(?P<y>\d{4})-(?P<m>\d{2})-(?P<d>\d{2})"
print(re.sub(named, r"\g<d>/\g<m>/\g<y>", dates))

# \g<1> avoids confusion when a digit follows the group number.
print(re.sub(r"(\d+)", r"\g<1>0", "Price 5"))
