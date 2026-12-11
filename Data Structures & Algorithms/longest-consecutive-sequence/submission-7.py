class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        nums_set = set(nums) #set of every num
        curr = 0
        result = 0
        target = min(nums_set) #place to start
        while len(nums_set) != 0:
            if target in nums_set:
                curr+=1
                nums_set.remove(target)
                target+=1
                result = max(result, curr)
            else:
                curr = 0
                target = min(nums_set)
        return result