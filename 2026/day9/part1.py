import sys

board: list[str] = [
    "#" + line.strip() + "#" for line in sys.stdin.read().strip().split("\n")
]
board.insert(0, "#" * len(board[0]))
board.append("#" * len(board[0]))

dir2chr: dict[str, str] = {
    "DA": "-",
    "DS": "F",
    "DW": "L",
    "AS": "7",
    "AW": "J",
    "SW": "|",
}

mod: bool = True
while mod:
    mod = False
    for i in range(1, len(board) - 1):
        for j in range(1, len(board[i]) - 1):
            if board[i][j] != ".":
                continue
            must: str = ""
            if board[i][j + 1] in ["-", "7", "J"]:
                must += "D"
            if board[i][j - 1] in ["-", "F", "L"]:
                must += "A"
            if board[i + 1][j] in ["|", "L", "J"]:
                must += "S"
            if board[i - 1][j] in ["|", "F", "7"]:
                must += "W"
            cant: str = ""
            if board[i][j + 1] in ["|", "F", "L", "#"]:
                cant += "D"
            if board[i][j - 1] in ["|", "J", "7", "#"]:
                cant += "A"
            if board[i + 1][j] in ["-", "F", "7", "#"]:
                cant += "S"
            if board[i - 1][j] in ["-", "J", "L", "#"]:
                cant += "W"
            if len(cant) == 2:
                must = ""
                for x in "DASW":
                    if x not in cant:
                        must += x
            if len(must) == 2:
                board[i] = board[i][:j] + dir2chr[must] + board[i][j + 1 :]
                mod = True

for line in board:
    print(line)

pt: dict[str, int] = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
cost: int = 0
for i, line in enumerate(board):
    for j, char in enumerate(line):
        if char in pt.keys():
            cost += pt[char] * (1 + (i - 1) + ((j - 1) * 1000))

print(cost)
