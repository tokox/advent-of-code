import sys

inp: list[str] = sys.stdin.read().strip().split("\n")
seed: str = inp[0].strip().split()[-1]
begin: int = int(inp[1].strip().split()[-1]) - 1 + 100000000000000
length: int = int(inp[2].strip().split()[-1])


passwd = seed
m = 0
s = len(seed)
while s < (begin + length):
    m += 1
    s += m

n = 0
while len(passwd) < m * 2:
    passwd += passwd[n : n + n + 1][::-1]
    n += 1

last = passwd[m - 2 : m - 2 + m - 1][::-1] + passwd[m - 1 : m - 1 + m][::-1]
s -= m + m - 1
begin -= s

print(last[begin : begin + length])
