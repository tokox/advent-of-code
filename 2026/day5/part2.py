import sys

ops = [op[1:-1] for op in sys.stdin.read().split()]


def apply(num: str, op: str):
    idx = op.find("->")
    if op.startswith("*"):
        return str(int(num) * int(op[1:]))
    elif op.startswith("/"):
        return str(int(num) // int(op[1:]))
    elif idx >= 0:
        return num.replace(op[:idx], op[idx + 2 :])
    elif op == "oct":
        return oct(int(num))[2:]
    elif op == "bksp":
        if len(num) == 1:
            return "0"
        return num[:-1]
    elif num == "0":
        return op
    else:
        return num + op


ans = set(["0"])
while True:
    new = set().union(
        *[
            set([x, apply(x, op)] if len(apply(x, op)) <= 4 else [x])
            for x in ans
            for op in ops
        ]
    )
    if ans == new:
        break
    ans = new

print(sum([int(x) for x in ans]))
