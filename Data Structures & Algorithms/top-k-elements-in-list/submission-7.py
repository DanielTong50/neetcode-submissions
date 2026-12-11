class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_count = {}
        for num in nums:
            nums_count[num] = nums_count.get(num, 0) + 1
        sorted_nums = [[] for i in range(len(nums) + 1)]
        for num, count in nums_count.items():
            sorted_nums[count].append(num)
        result = []
        for i in range(len(sorted_nums)-1, 0, -1):
            for num in sorted_nums[i]:
                result.append(num)
        return result[0:k]
