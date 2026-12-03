import sys

arr = sys.stdin.read().strip().split()

ans = 0
for i in range(len(arr)):
	for j in range(len(arr[0])):
		for k in range(0, max(len(arr), len(arr[0]))):
			if i+k >= len(arr) or j+k >= len(arr[0]):
				break
			for l in range(1, max(len(arr), len(arr[0]))):
				s = [(i, j), (i+k, j-l), (i+l, j+k), (i+k+l, j-l+k)]
				if any(x < 0 or y < 0 or x >= len(arr) or y >= len(arr[0]) for (x, y) in s):
					break
				ans += all([arr[x][y] == '#' for (x, y) in s])

print(ans)
