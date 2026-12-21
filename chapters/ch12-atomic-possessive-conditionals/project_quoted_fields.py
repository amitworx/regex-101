import re

# A field is either "quoted, where "" is an escaped quote" or a plain run of non-commas.
FIELD = re.compile(r"""
    (?:^|,)                       # start of line or a comma
    (?P<q>")?                     # an optional opening quote
    (?P<value>
        (?(q)                     # IF the field opened with a quote:
            (?:[^"]|"")*+         #   anything but a lone quote, possessively
        |                         # ELSE:
            [^,]*+                #   anything but a comma, possessively
        )
    )
    (?(q)")                       # if quoted, require the closing quote
""", re.X)

line = 'Ada,"Lovelace, Countess","said ""hi""",,42'
print([m["value"].replace('""', '"') for m in FIELD.finditer(line)])
