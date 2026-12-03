import sys

arr = sys.stdin.read().strip().split()

ans = 0
for i in range(len(arr)):
	for j in range(len(arr[0])):
		for k in range(1, min(len(arr)-i, len(arr[0])-j)):
			if arr[i][j] == '#' and arr[i+k][j] == '#' and arr[i+k][j+k] == '#' and arr[i][j+k] == '#':
				ans = ans + 1
print(ans)
