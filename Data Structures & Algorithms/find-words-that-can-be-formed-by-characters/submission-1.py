from collections import Counter
class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        d = Counter(chars)
        res = 0

        for word in words:
            copy = d.copy()
            flag = True
            for ch in word:
                if ch in copy and copy.get(ch) > 0:
                    copy[ch] = copy.get(ch) - 1
                else:
                    flag = False
                    break
            if flag:    
                res += len(word)    
        return res