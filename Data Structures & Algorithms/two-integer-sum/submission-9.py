class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #store value:index of nums
        #go through nums and check if current value has a pair that we've seen (that adds up to target)
        #if it does -> then return array of current index, and index of complement value
        #otherwise add that to seen (which could complement future)
        values_indicies = {}
        for i in range(len(nums)):
            x = target - nums[i]
            if x in values_indicies:
                return [values_indicies[x], i]
            else:
                values_indicies[nums[i]] = i
