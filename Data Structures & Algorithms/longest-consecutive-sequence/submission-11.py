class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        #signify the start of a sequence if n-1 does not exist, skip otherwise
        nums_set = set(nums)
        result = 0
        curr = 0
        for num in nums_set:
            if (num - 1) not in nums_set:
                target = num
                while target in nums_set:
                    curr+=1
                    target+=1
                if curr >= result:
                    result = curr
            curr = 0
        return result