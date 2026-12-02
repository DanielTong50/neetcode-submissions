class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        duplication_set = set()
        for num in nums:
            if num in duplication_set:
                return True
            else:
                duplication_set.add(num)
        return False