import itertools

with open("2026/Day5/test") as f:
    btns = f.read().split()


def get_num(l):
    num = 0
    for i in l:
        if "*" in i:
            num = num * int(i[i.index("*")+1 : -1]) #can be simply i[-2] as inp has 1 digit only but used this just to be safe
        
        elif "/" in i:
            num = num // int(i[i.index("/")+1 : -1]) #can also be i[-2]
        
        elif "->" in i:
            a = i[1:i.index("->")]
            b = i[i.index("->")+2 : -1]
            num = int(str(num).replace(a, b))
        
        elif i == "[oct]":
            num = int(oct(num)[2:])

        elif i == "[bksp]":
            num//= 10

        else: #"A"

            num = int(str(num) + i[1:-1])

    return num

seq = itertools.product(btns, repeat=3)

nums = set()
for s in seq:
    nums.add(get_num(s))

print(sum(nums))

