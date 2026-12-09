import sys

inp: list[str] = sys.stdin.read().strip().split("\n")
seed: str = inp[0].strip().split()[-1]
begin: int = int(inp[1].strip().split()[-1]) - 1
length: int = int(inp[2].strip().split()[-1])


passwd = seed
n = 0
while len(passwd) < begin + length:
    passwd = passwd + passwd[n : n + n + 1][::-1]
    n += 1

print(passwd[begin : begin + length])
