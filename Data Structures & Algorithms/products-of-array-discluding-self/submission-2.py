class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #nums = [1,2,4,6]
        #brute force would be to deal with case where 1 zero exists, 2 zeros exist, and no zeros exist
        zeros = []
        result = []
        for i in range(len(nums)):
            if nums[i] == 0:
                zeros.append(i)
        if len(zeros) == 0:
            #no zeros
            product = 1
            for num in nums:
                product*=num
            for num in nums:
                result.append(int(product/num))
        elif len(zeros) == 1:
            product = 1
            for num in nums:
                if num != 0:
                    product*=num
            for i in range(len(nums)):
                if i == zeros[0]:
                    result.append(product)
                else:
                    result.append(0)
        else:
            for num in nums:
                result.append(0)
        return result
            