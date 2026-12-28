class Solution(object):
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                l = max(0, i - v)
                r = min(n - 1, i + v)
                diff[l] += 1
                diff[r + 1] -= 1

        ans = 0
        cover = 0
        visible = [False] * n

        for i in range(n):
            cover += diff[i]
            visible[i] = cover > 0

        i = 0
        while i < n:
            if visible[i]:
                i += 1
            else:
                ans += 1
                i += 3

        return ans