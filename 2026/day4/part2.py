import sys

barcode = "".join([line.strip() for line in sys.stdin.readlines()])


def update(pattern, barcode):
    for i in range(len(barcode)):
        if pattern[i % len(pattern)] == "?" and barcode[i] != "?":
            pattern = (
                pattern[: i % len(pattern)]
                + barcode[i]
                + pattern[i % len(pattern) + 1 :]
            )
        if pattern[i % len(pattern)] != "?" and barcode[i] == "?":
            continue
        if pattern[i % len(pattern)] == "?" and barcode[i] == "?":
            continue
        if pattern[i % len(pattern)] != barcode[i]:
            return False
    return True


for i in range(len(barcode)):
    if update("?" * (i + 1), barcode):
        print(i + 1)
        break
