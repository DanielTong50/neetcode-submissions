class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_count = {}
        sorted_order = []
        for num in nums:
            nums_count[num] = nums_count.get(num, 0) + 1
        sorted_order = sorted(nums_count.keys(), key=lambda item: nums_count[item], reverse=True)
        return sorted_order[:k]
