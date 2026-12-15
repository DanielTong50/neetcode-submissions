class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        r = 0
        count = {}
        longest = 0
        temp = 0
        while r < len(s):
            if s[r] not in count:
                temp+=1
            else:
                prev_l = l
                l = count[s[r]] + 1
                for y in range(prev_l, l, 1):
                    count.pop(s[y])
                temp = r - l
                temp+=1
            count[s[r]] = r
            r+=1
            longest = max(temp, longest)
        return longest
        
            
            