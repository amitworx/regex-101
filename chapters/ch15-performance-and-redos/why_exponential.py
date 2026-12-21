from itertools import product

# How many ways can (\w+)+ split "aaaa" into one or more non-empty pieces?
text = "aaaa"
ways = []
for cuts in product([False, True], repeat=len(text) - 1):
    pieces, current = [], text[0]
    for cut, ch in zip(cuts, text[1:]):
        if cut:
            pieces.append(current)
            current = ch
        else:
            current += ch
    ways.append(pieces + [current])

print(len(ways), "ways, for example:", ways[:4])
print("for 40 characters:", 2 ** 39, "ways")
