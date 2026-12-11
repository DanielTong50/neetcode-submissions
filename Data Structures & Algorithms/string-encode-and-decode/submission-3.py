class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for s in strs:
            result += str(len(s)) + "#" + s
        return result

    def decode(self, s: str) -> List[str]:
        result = []

        i = 0
        while i < len(s):
            curr = i
            while s[curr] != "#":
                curr += 1
            count = int(s[i:curr])
            result.append(s[curr + 1 : curr + 1 + count])
            i = curr + 1 + count
        return result
