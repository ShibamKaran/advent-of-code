with open("2026/Day7/test", "r") as f:
    ins = f.read().splitlines()

known_coords = {}

def find_coords(u):
    if u in known_coords:
        return known_coords[u]
    
    for i in ins:
        l = i.split()
        if l[0] == u:
            if len(l) == 4: # is at
                x, y = l[-1].split(",")
                known_coords[u] = (int(x), int(y))
                return known_coords[u]
            
            elif len(l) == 5: # is from
                st = find_coords(l[-1])
                x1, y1 = st      #int
                x2, y2 = l[2].split(",")
                known_coords[u] = (x1 + int(x2), y1 + int(y2))
                return known_coords[u]

            elif len(l) == 6: # is between
                st1 = find_coords(l[-3])
                st2 = find_coords(l[-1])
                x1, y1 = st1
                x2, y2 = st2
                known_coords[u] = ((x1 + x2) // 2, (y1 + y2) // 2)
                return known_coords[u]


ans = find_coords("SHOVEL")
print(ans)

                