import sys

c: list[tuple[int, int]] = [(47, 30), (29, 59), (56, 35)]
l: int = 2026
# c: list[tuple[int, int]] = [(11, 20), (10, 22), (12, 20)]
# l: int = 7


e: list[tuple[int, int]] = [
    (int(line.split("-")[0]), int(v))
    for line in sys.stdin.read().strip().split()
    for v in line.strip().split("-")[1].split(",")
]

# print("e:", e)

g: dict[int, list[int]] = {}
for a, b in e:
    g[a] = g.get(a, [])
    g[a].append(b)
    g[b] = g.get(b, [])
    g[b].append(a)

# print("g:", g)

p: list[int] = []
for a in g.keys():
    if len(g[a]) == 2:
        p = [a, g[a][0]]
        break

# print("p:", p)

while len(g[p[-1]]) == 3:
    for a in g[p[-1]]:
        if len(g[a]) <= 3 and a != p[-2]:
            p.append(a)
            break

# print("p:", p)

t: list[list[int]] = [p]
while len(t) < len(t[0]):
    n = []
    for i, a in enumerate(t[-1]):
        for b in g[a]:
            if i > 0 and b == t[-1][i - 1]:
                continue
            if i + 1 < len(t[-1]) and b == t[-1][i + 1]:
                continue
            if len(t) > 1 and b == t[-2][i]:
                continue
            n.append(b)
    t.append(n)

# print("t:", t)

ct: list[tuple[int, int]] = [(-1, -1) for _ in range(3)]
for i, p in enumerate(t):
    for j, a in enumerate(p):
        if a <= 3:
            ct[a - 1] = (i, j)
        if a == l:
            print("l:", i, j)

print("ct:", ct)

print("c:", c)
