class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_volume = 0
        l = 0
        r = len(heights) - 1
        while l < r:
            temp = (r-l) * min(heights[l], heights[r])
            max_volume = max(temp, max_volume)
            if heights[l] < heights[r]:
                l+=1
            else:
                r-=1
        return max_volume