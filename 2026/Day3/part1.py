with open("2026/Day3/test", "r") as f:
    lines = f.read().splitlines()
    idxs = []
    for i in range(len(lines)):
        t = []
        for j in range(len(lines[i])):
            if lines[i][j] == "#":
                t.append((i, j))
        idxs.append(t)

sq = []
for i in range(len(idxs)-1):
    for j in range(len(idxs[i])-1):
        for k in range(j+1, len(idxs[i])):
            x1, y1 = idxs[i][j]
            x2, y2 = idxs[i][k]
            l = i + y2 - y1
            if l < len(idxs):
                if (l, y1) in idxs[l] and (l, y2) in idxs[l]:
                    sq.append(((x1, y1), (x2, y2), (l, y1), (l, y2)))

print(len(sq))