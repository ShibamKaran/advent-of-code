import z3

with open("2026/Day7/test", "r") as f:
    ins = f.read().splitlines()

x = {}
y = {}

for i in ins:
    l = i.split()
    for j in l:
        if j.isupper() and j not in x:
            x[j] = z3.Real(f"x_{j}")
            y[j] = z3.Real(f"y_{j}")

s = z3.Solver()

for i in ins:
    l = i.split()

    if len(l) == 4: #is at
        a, b = l[-1].split(",")
        a, b = int(a), int(b)
        s.add(x[l[0]] == a)
        s.add(y[l[0]] == b)

    elif len(l) == 5: # is from
        a, b = l[2].split(",")
        a, b = int(a), int(b)
        s.add(x[l[0]] == x[l[-1]] + a)
        s.add(y[l[0]] == y[l[-1]] + b)

    elif len(l) == 6: #is between
        s.add(2 * x[l[0]] == x[l[-1]] + x[l[-3]])
        s.add(2 * y[l[0]] == y[l[-1]] + y[l[-3]])

s.check()
m = s.model()
print(m[x["X"]], m[y["X"]])

        

