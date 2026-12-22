class Solution(object):
    def minDeletion(self, s, k):
        freq = sorted([s.count(c) for c in set(s)])

        deletions = 0
        while len(freq) > k:
            deletions += freq.pop(0)

        return deletions