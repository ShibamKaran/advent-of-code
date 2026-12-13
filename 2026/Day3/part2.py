
with open("2026/Day3/test", "r") as f:
    lines = f.read().splitlines()
 
idxs = set()
for i in range(len(lines)):
    for j in range(len(lines[i])):
        if lines[i][j] == "#":
            idxs.add((i, j))

points = list(idxs)
sq = set()

for i in range(len(points)):
    x1, y1 = points[i]
    for j in range(i + 1, len(points)):
        x2, y2 = points[j]
        dx = x2 - x1
        dy = y2 - y1

        p3 = (x1 - dy, y1 + dx)
        p4 = (x2 - dy, y2 + dx)
        if p3 in idxs and p4 in idxs:
            sq.add(frozenset(((x1, y1), (x2, y2), p3, p4)))


print(len(sq))