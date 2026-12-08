# shouldn't work lol

import sys

g: dict[str, tuple[str, tuple[int, int], list[str]]] = {}
for line in sys.stdin.read().strip().split("\n"):
    line = line.strip()
    words = line.split()
    nums = lambda ppp: (int(ppp.split(",")[0]), int(ppp.split(",")[1]))
    if len(words) == 4:
        g[words[0]] = (
            "c",
            nums(words[-1]),
            [],
        )
    elif len(words) == 5:
        g[words[0]] = ("r", nums(words[2]), [words[-1]])
    elif len(words) == 6:
        g[words[0]] = ("b", (-1, -1), [words[-1], words[-3]])
    else:
        raise RuntimeError("wrong input")


def solve(
    g: dict[str, tuple[str, tuple[int, int], list[str]]], v: str
) -> tuple[int, int]:

    if g[v][0] == "c":
        return g[v][1]
    if g[v][0] == "r":
        x, y = solve(g, g[v][2][0])
        dx, dy = g[v][1]
        g[v] = ("c", (dx + x, dy + y), [])
        return solve(g, v)
    if g[v][0] == "b":
        x1, y1 = solve(g, g[v][2][0])
        x2, y2 = solve(g, g[v][2][1])
        g[v] = ("c", ((x1 + x2) // 2, (y1 + y2) // 2), [])
        return solve(g, v)
    return (-1, -1)


print(solve(g, "SHOVEL"))
