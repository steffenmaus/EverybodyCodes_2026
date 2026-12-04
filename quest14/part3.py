from collections import defaultdict
import heapq

with open('input3.txt') as file:
    lines = [line.rstrip() for line in file]


def get_all_nei(p):
    x, y = p
    r = [(x, y + 1), (x, y - 1), (x + 1, y), (x - 1, y)]
    return r


def f(a, b):
    DONE = set()
    subsets = []
    s1 = set(my_neigh[a]) | {a}
    s2 = set(my_neigh[b]) | {b}
    if s1 & s2 and s1 & s2 != {'.'}:
        subsets.append(s1 | s2)
    else:
        subsets.append(s1)
        subsets.append(s2)

    for sub in subsets:
        DONE |= sub

    Q = []
    for (a, b), v in edges.items():
        heapq.heappush(Q, (v, a, b))
    total_costs = 0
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
            if '.' not in (a, b):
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

    return total_costs


X = len(lines[0])
Y = len(lines)

symbols = {'.'}
maze = {}
for y in range(Y):
    for x in range(X):
        c = lines[y][x]
        maze[(x, y)] = c
        symbols.add(c)

corners = set()

for p in maze:
    for n in get_all_nei(p):
        if n not in maze or maze[p] != maze[n]:
            corners.add(tuple(sorted([p, n])))

my_neigh = defaultdict(list)
edges = defaultdict(int)
for a, b in corners:
    s1 = maze.get(a, '.')
    s2 = maze.get(b, '.')
    edges[tuple(sorted([s1, s2]))] += 1
    my_neigh[s1].append(s2)
    my_neigh[s2].append(s1)

opt = 10 ** 6
for a in symbols:
    for b in symbols:
        if a > b and '.' not in (a, b):
            opt = min(opt, f(a, b))

print(opt)
