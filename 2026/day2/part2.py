import sys
from functools import cmp_to_key

instr = sys.stdin.read().strip()

c2p = {'r': 6, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

best = sorted(list(instr), key=cmp_to_key(lambda a, b: c2p[b]-c2p[a]))

r = 0
p = 0
for c in best:
	np = c2p[c]
	if np <= p:
		r += np-p+6
	else:
		r += np-p
	p = np
print(r)
