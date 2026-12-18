from collections import deque

class Solution(object):
    def minimumCost(self, nums, cost, k):
        n = len(nums)

        p = [0] * (n + 1)
        c = [0] * (n + 1)

        for i in range(n):
            p[i + 1] = p[i] + nums[i]
            c[i + 1] = c[i] + cost[i]

        INF = float('inf')
        prev = [INF] * (n + 1)
        prev[0] = 0

        ans = INF

        for i in range(1, n + 1):
            cur = [INF] * (n + 1)
            hull = deque()

            for r in range(i, n + 1):
                l = r - 1

                if prev[l] != INF:
                    m = -c[l]
                    b = prev[l]

                    while len(hull) >= 2:
                        m1, b1 = hull[-2]
                        m2, b2 = hull[-1]

                        if (b2 - b1) * (m2 - m) >= (b - b2) * (m1 - m2):
                            hull.pop()
                        else:
                            break

                    hull.append((m, b))

                x = p[r] + k * i

                while len(hull) >= 2:
                    m1, b1 = hull[0]
                    m2, b2 = hull[1]

                    if m2 * x + b2 <= m1 * x + b1:
                        hull.popleft()
                    else:
                        break

                if hull:
                    m, b = hull[0]
                    cur[r] = x * c[r] + m * x + b

            ans = min(ans, cur[n])
            prev = cur

        return ans