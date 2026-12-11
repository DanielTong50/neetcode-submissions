class Solution:
    #approach, use # to separate characters
    def encode(self, strs: List[str]) -> str:
        #add length of string, #, and then string
        result = ""
        for s in strs:
            result+=str(len(s))
            result+="#"
            result+=s
        return result

    def decode(self, s: str) -> List[str]:
        #calculate the index of the size
        #convert that string of the size to int
        #add careful indexing of the word using the size and the starting point
        #lets say 12 is the size
        # 1 -> 0
        # 2 -> 1
        # # -> 2
        # characters 3:7 (5 characters)
        #move to start of next size
        result = []
        i = 0
        while i < len(s):
            curr = i
            while s[curr] != "#":
                curr+=1
            count = int(s[i:curr]) #would include 1,2 (up to index 2 not including)
            #i still has not changed
            #curr points to the #
            curr+=1
            end = curr + count
            #curr now points to the start of the word, end points to the end
            #curr -> 3 end -> 8
            result.append(s[curr:end])
            i = end
            #i points now to end which is the start of the next one
        return result