class Solution:
    def canSeePersonsCount(self, heights: List[int]) -> List[int]:
        stack = []
        i = len(heights) - 1
        while i >= 0:
            count = 0
            while stack:
                if heights[i] >= stack[-1]:
                    stack.pop()
                    count+=1
                else:
                    count+=1
                    break
            stack.append(heights[i])
            heights[i] = count
            i-=1
        return heights
            