class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort()
        i = 0
        while i < len(nums):
            if i > 0 and nums[i] == nums[i-1]:
                x = 1
            else:
                target = nums[i]
                l = i + 1
                r = len(nums) - 1
                while l < r:
                    total = target + nums[l] + nums[r]
                    if total < 0:
                        l+=1
                    elif total >0:
                        r-=1
                    else:
                        result.append([target, nums[l], nums[r]])
                        l+=1
                        while l < r and nums[l] == nums[l-1]:
                            l+=1
            i+=1
        return result
