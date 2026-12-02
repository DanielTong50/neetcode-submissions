class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group_anagrams = {} #tuple:list of strs
        for i in range(len(strs)):
            #create tuple key of dictionary values for each str strs[i]
            tuple_key = self.createTupleKey(strs[i])
            if tuple_key in group_anagrams:
                group_anagrams[tuple_key].append(strs[i])
            else:
                group_anagrams[tuple_key] = [strs[i]]
        result = []
        for key,value in group_anagrams.items():
            result.append(value)
        return result

    def createTupleKey(self, strs: str) -> Tuple[str]:
        temp_dict = {}
        for s in strs:
            temp_dict[s] = temp_dict.get(s,0) + 1
        return tuple(sorted(temp_dict.items()))
            
        
            
