class Solution:
    def trap(self, height: List[int]) -> int:
        left_max = 0
        right_max = 0
        l = 0
        r = len(height) -1
        water = 0
        while l < r:
            if l == 0 and r == len(height) - 1:
                left_max = height[0]
                right_max = height[len(height)-1]

            if left_max < right_max: #left max is limiting
                water+= max(0, left_max - height[l])
                l+=1
            else:
                water+= max(0,right_max - height[r])
                r-=1
            left_max = max(left_max, height[l])
            right_max = max(right_max, height[r])
        return water
