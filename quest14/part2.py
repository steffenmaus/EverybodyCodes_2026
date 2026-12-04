from collections import defaultdict
import heapq

with open('input2.txt') as file:
    lines = [line.rstrip() for line in file]


def get_all_nei(p):
    x, y = p
    r = [(x, y + 1), (x, y - 1), (x + 1, y), (x - 1, y)]
    return r


X = len(lines[0])
Y = len(lines)

symbols = {'.'}
maze = {}
for y in range(Y):
    for x in range(X):
        c = lines[y][x]
        maze[(x, y)] = c
        symbols.add(c)

borders = set()

for p in maze:
    for n in get_all_nei(p):
        if n not in maze or maze[p] != maze[n]:
            borders.add(tuple(sorted([p, n])))

edges = defaultdict(int)
for a, b in borders:
    s1 = maze.get(a, '.')
    s2 = maze.get(b, '.')
    edges[tuple(sorted([s1, s2]))] += 1

Q = []
for (a, b), v in edges.items():
    heapq.heappush(Q, (v, a, b))

costs, a, b = heapq.heappop(Q)
total_costs = costs
subsets = [{a, b}]
DONE = {a, b}
while DONE != symbols or not all(['.' in sub for sub in subsets]):
    costs, a, b = heapq.heappop(Q)
    if a not in DONE and b not in DONE:
        DONE |= {a, b}
        total_costs += costs
        subsets.append({a, b})
    elif a in DONE and b not in DONE:
        DONE.add(b)
        total_costs += costs
        for sub in subsets:
            if a in sub:
                sub.add(b)
    elif a not in DONE and b in DONE:
        DONE.add(a)
        total_costs += costs
        for sub in subsets:
            if b in sub:
                sub.add(a)
    elif a in DONE and b in DONE:
        for sub in subsets:
            if a in sub:
                sub1 = sub
            if b in sub:
                sub2 = sub
        if sub1 != sub2:
            total_costs += costs
            subsets.append(sub1 | sub2)
            subsets.remove(sub1)
            subsets.remove(sub2)

print(total_costs)
