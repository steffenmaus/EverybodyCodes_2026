with open('input1.txt') as file:
    lines = [line.rstrip() for line in file]


def f(a, b):
    val = 0
    for i in range(len(b)):
        val += int(b[i]) * (int(a[i]) ** (len(b) - 1 - i))
    return val


total = 0
for l in lines:
    a, b = l.split("-")[1].split()
    total += f(a, b)

print(total)
