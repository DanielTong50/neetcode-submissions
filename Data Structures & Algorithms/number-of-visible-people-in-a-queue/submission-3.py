class Solution:
    def canSeePersonsCount(self, heights: List[int]) -> List[int]:
        #height[i], where i = len(height)-1
        height_stack =[]
        i = len(heights)-1
        while i >= 0:
            count = 0
            while height_stack:
                #case where shorter
                if heights[i] > height_stack[-1]:
                    height_stack.pop()
                    count+=1
                elif heights[i] == height_stack[-1]:
                    height_stack.pop()
                    count+=1
                    break
                else:
                    count+=1
                    break
            height_stack.append(heights[i])
            heights[i] = count
            i-=1
        return heights