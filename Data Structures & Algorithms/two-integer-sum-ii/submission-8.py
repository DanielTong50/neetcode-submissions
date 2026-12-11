class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers)-1
        while left < right:
            random_ahh = numbers[left] + numbers[right]
            if random_ahh == target:
                return [left+1, right+1]
            elif random_ahh < target:
                left +=1
            else:
                right-=1
        