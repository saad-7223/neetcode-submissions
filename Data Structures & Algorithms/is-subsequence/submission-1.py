class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if len(s) == 0:
            return True

        l , r = 0 , 0 
        counter = 0
        while r < len(t) and l < len(s):
            if s[l] == t[r]:
                l += 1
                r += 1
                counter += 1
            else:
                r += 1
            if counter == len(s):
                return True
        return False