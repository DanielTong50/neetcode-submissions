class Solution:
    alphabet = {
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 
    'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
    'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 
    'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z',
    '0', '1', '2', '3', '4', '5', '6', '7', '8', '9'
}
    def isPalindrome(self, s: str) -> bool:
        l = 0
        r = len(s) -1
        while l < r:
            while s[l] not in self.alphabet and l < r:
                l+=1
            while s[r] not in self.alphabet and r > l:
                r-=1
            if s[l].upper() != s[r].upper():
                return False
            l+=1
            r-=1
        return True
