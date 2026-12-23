class Solution(object):
    def appealSum(self, s):
        last = {}
        total = 0
        curr = 0

        for i, ch in enumerate(s):
            curr += i - last.get(ch, -1)
            total += curr
            last[ch] = i

        return total