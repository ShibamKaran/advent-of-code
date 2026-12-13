with open("2026/Day1/test") as f:
    lines = f.read().splitlines()
    for i in range(len(lines)):
        lines[i] = int(lines[i])

n = list(set(lines))
n.sort(key = lines.count, reverse = True)
ans = n[0] * n[1] * n[2]
print(ans)