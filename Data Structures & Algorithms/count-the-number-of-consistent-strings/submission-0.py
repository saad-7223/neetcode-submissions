class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        counter = 0
        allow_set = set()
        for ch in allowed:
            allow_set.add(ch)

        for word in words:
            flag = True
            for ch in word:
                if ch not in allow_set:
                    flag = False
                    break
            if flag:
                counter += 1
                
        return counter