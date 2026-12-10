
class Solution(object):
    def arrayChange(self, nums, operations):
        pos = {num: i for i, num in enumerate(nums)}

        for a, b in operations:
            idx = pos[a]
            nums[idx] = b
            pos[b] = idx
            del pos[a]

        return nums
