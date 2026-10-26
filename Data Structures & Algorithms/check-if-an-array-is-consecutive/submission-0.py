class Solution:
    def isConsecutive(self, nums: List[int]) -> bool:
        sorted_set = set(nums)
        min_val = min(nums)
        for i in range(len(nums)):
            if min_val not in sorted_set:
                return False
            min_val = min_val + 1
        return True
                