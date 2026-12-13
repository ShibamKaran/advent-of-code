with open("2026/Day2/test") as f:
    p = f.read()

d = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

s = 0
curr = 0
for i in p:
    nxt = d[i] - curr
    if nxt <= 0:
        s += nxt + 6
    else:
        s += nxt
    curr = d[i]
print(s)