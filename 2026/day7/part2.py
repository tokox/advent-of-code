import sys
import numpy

names: set[str] = set()
equat: list[list[tuple[int, str]]] = []
const: list[int] = []


def add(c: tuple[int, int], e: list[tuple[int, str]]):
    const.append(c[0])
    equat.append([])
    for m, v in e:
        equat[-1].append((m, v + "_x"))
        names.add(v + "_x")
    const.append(c[1])
    equat.append([])
    for m, v in e:
        equat[-1].append((m, v + "_y"))
        names.add(v + "_y")


for line in sys.stdin.read().strip().split("\n"):
    line = line.strip()
    words = line.split()
    nums = lambda ppp: (int(ppp.split(",")[0]), int(ppp.split(",")[1]))
    if len(words) == 4:
        add(nums(words[-1]), [(1, words[0])])
    elif len(words) == 5:
        add(nums(words[2]), [(1, words[0]), (-1, words[-1])])
    elif len(words) == 6:
        add((0, 0), [(1, words[-3]), (1, words[-1]), (-2, words[0])])
    else:
        raise RuntimeError("wrong input")

order = sorted(names)

coeff = numpy.zeros((len(const), len(order)), dtype=int)
for i, e in enumerate(equat):
    for m, v in e:
        coeff[i][order.index(v)] = m
const_np = numpy.array(const, dtype=int)

# print(coeff)
# print(const_np)

result, _, _, _ = numpy.linalg.lstsq(coeff, const_np)
# print(result)

answer = [round(v) for v in result]
coords: dict[str, tuple[int, int]] = {}
for i, v in enumerate(answer):
    if order[i].endswith("_x"):
        coords[order[i][:-2]] = (v, coords.get(order[i][:-2], (0, 0))[1])
    if order[i].endswith("_y"):
        coords[order[i][:-2]] = (coords.get(order[i][:-2], (0, 0))[0], v)

# print(coords)

print(coords["X"])
