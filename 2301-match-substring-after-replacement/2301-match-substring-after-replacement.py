
class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        mp = {}

        for old, new in mappings:
            if old not in mp:
                mp[old] = set()
            mp[old].add(new)

        m = len(sub)
        n = len(s)

        for i in range(n - m + 1):
            match = True

            for j in range(m):
                if s[i + j] != sub[j] and s[i + j] not in mp.get(sub[j], set()):
                    match = False
                    break

            if match:
                return True

        return False
