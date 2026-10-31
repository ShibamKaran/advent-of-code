with open("2016/Day10/test") as f:
    lines = f.read().splitlines()
    data = []
    for line in lines:
        if "value" in line:
            ls = line.split()
            data.append((int(ls[1]), ls[-2]+ls[-1])) # value of chip, bot no (len = 2)
        elif "gives" in line:
            ls = line.split()
            data.append((ls[0]+ls[1], ls[5]+ls[6], ls[-2]+ls[-1])) # bot no, low target, high target, (len = 3)
bot = {}
i = 0 
len_changed = False
ans = None
while len(data) > 0:
    if i >= len(data):
        i = 0

    if len(data[i]) == 2: #value
        bot.setdefault(data[i][1], [])
        bot[data[i][1]].append(data[i][0])
        len_changed = True

    elif len(data[i]) == 3: #give
        if data[i][0] in bot and len(bot[data[i][0]]) == 2:
            bot.setdefault(data[i][1], [])
            bot.setdefault(data[i][2], [])

            if sorted(bot[data[i][0]]) == [17, 61]:
                ans = data[i][0]
            
            
            bot[data[i][1]].append(min(bot[data[i][0]]))
            bot[data[i][2]].append(max(bot[data[i][0]]))
            bot[data[i][0]] = []
            len_changed = True

    if len_changed:
        data.pop(i)
        len_changed = False
    else:
        i += 1
print(ans[3:])