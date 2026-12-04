with open('input2.txt') as file:
    lines = [line.rstrip() for line in file]


def f(a, b):
    val = 0
    lb = len(b)
    if len(a) < lb:
        a = a * ((lb // len(a)) + 1)
    if len(a) > lb:
        a = a[len(a) - lb:]
    for i in range(lb):
        val += int(b[i]) * (int(a[i]) ** (lb - 1 - i))
    return val


total = 0
for l in lines:
    a, b = l.split("-")[1].split()
    total += f(a, b)

print(total)
