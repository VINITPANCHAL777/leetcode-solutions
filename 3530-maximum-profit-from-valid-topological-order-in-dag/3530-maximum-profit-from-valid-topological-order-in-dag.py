import numpy as np

class Solution(object):
    def maxProfit(self, n, edges, score):
        """
        :type n: int
        :type edges: List[List[int]]
        :type score: List[int]
        :rtype: int
        """
        pre = [0] * n
        for u, v in edges:
            pre[v] |= 1 << u

        dp = np.full(1 << n, -1, dtype=np.int32)
        dp[0] = 0

        cnt = np.zeros(1, dtype=np.int8)
        for _ in range(n):
            cnt = np.concatenate((cnt, cnt + 1))

        for k in range(n):
            cur = np.flatnonzero((cnt == k) & (dp >= 0))
            val = dp[cur]
            for j in range(n):
                ok = (cur & (pre[j] | (1 << j))) == pre[j]
                nxt = cur[ok] | (1 << j)
                dp[nxt] = np.maximum(dp[nxt], val[ok] + score[j] * (k + 1))

        return int(dp[-1])