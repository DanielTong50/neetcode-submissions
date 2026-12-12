class Solution:
    def canSeePersonsCount(self, heights: List[int]) -> List[int]:
        for i in range(len(heights)-1):
            count = 0
            lower = 0
            for j in range(i + 1, len(heights), 1):
                if heights[j] >= heights[i]:
                    count+=1
                    break
                if heights[j] > lower:
                    count+=1
                    lower = max(lower, heights[j])
            heights[i] = count
        heights[len(heights)-1] = 0
        return heights
            
        