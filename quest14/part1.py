with open('input1.txt') as file:
    lines = [line.rstrip() for line in file]


def get_all_nei(p):
    x, y = p
    r = [(x, y + 1), (x, y - 1), (x + 1, y), (x - 1, y)]
    return r


X = len(lines[0])
Y = len(lines)

maze = {}
for y in range(Y):
    for x in range(X):
        maze[(x, y)] = lines[y][x]

corners = set()

for p in maze:
    for n in get_all_nei(p):
        if n not in maze or maze[p] != maze[n]:
            corners.add(tuple(sorted([p, n])))

print(len(corners))
