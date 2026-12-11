
from bisect import bisect_left

class Solution(object):
    def canMakeSubsequence(self, s, t):
        n = len(t)
        pos = [[] for _ in range(26)]

        for i, c in enumerate(t):
            pos[ord(c) - ord('a')].append(i)

        zero = 0
        one = 0

        for c in s:
            arr = pos[ord(c) - ord('a')]

            x = bisect_left(arr, zero)
            new_zero = arr[x] + 1 if x < len(arr) else n + 1

            y = bisect_left(arr, one)
            exact = arr[y] + 1 if y < len(arr) else n + 1

            replace = zero + 1 if zero < n else n + 1

            one = min(exact, replace)
            zero = new_zero

        return one <= n
