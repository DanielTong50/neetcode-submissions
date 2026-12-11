class Solution:
    def trap(self, height: List[int]) -> int:
        left_max = [None] * len(height)
        right_max = [None] * len(height)
        water = 0
        for i in range(len(height)):
            if i == 0:
                left_max[i] = height[i]
            else:
                left_max[i] = (max(left_max[i-1], height[i]))
        for i in range(len(height)-1,-1,-1):
            if i == len(height)-1:
                right_max[i] = height[len(height)-1]
            else:
                right_max[i] = max(height[i], right_max[i+1])
        for i in range(len(height)):
            water+=min(right_max[i],left_max[i])-height[i]
        return water
            