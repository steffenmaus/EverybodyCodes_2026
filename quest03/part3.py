with open('input3.txt') as file:
    lines = [line.rstrip() for line in file]


def f(a, b):
    val = 0
    lb = len(b)
    p = len(a) - 1
    while len(a) < lb:
        a = a[p] + a
    if len(a) > lb:
        a = a[len(a) - lb:]
    for i in range(lb):
        val += int(b[i]) * (int(a[i]) ** (lb - 1 - i))
    return val


total = 0
for l in lines:
    a, b = l.split("-")[1].split()
    res = f(a, b)
    for b2 in range(int(b)):
        if f(a, str(b2)) == res:
            break
    else:
        total += res

print(total)
