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


def combi(num: str, ops: list[str], depth: int):
    if depth == 0:
        return set([int(num)])
    ans = set()
    for op in ops:
        ans = ans.union(combi(apply(num, op), ops, depth - 1))
    return ans


print(sum(combi("0", ops, 3)))
