import sys

instr = sys.stdin.read().strip()

c2p = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
r = 0
p = 0
for c in instr:
	np = c2p[c]
	if np <= p:
		r += np-p+6
	else:
		r += np-p
	p = np
print(r)
