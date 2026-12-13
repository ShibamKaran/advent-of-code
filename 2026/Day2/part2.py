with open("2026/Day2/test") as f:
    p = f.read()

d = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

def get_score(p):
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


x = ["r"]
p = p.replace("r", "", 1)

c = "roygbv"
t = len(p)
for i in range(t):
    nxt = x[i]
    while nxt not in p:
        nxt = c[c.index(nxt)-1]
    x.append(nxt)
    p = p.replace(nxt, "", 1)


x = "".join(x)
get_score(x)