import sys
import collections

idlist = list(map(int, sys.stdin.buffer.read().split()))
idcnt = dict(collections.Counter(idlist))
idsort = sorted(set([(cnt, num) for (num, cnt) in idcnt.items()]))
print(idsort[-1][1] * idsort[-2][1] * idsort[-3][1])
