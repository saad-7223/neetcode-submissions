from collections import Counter
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        if len(ransomNote) > len(magazine):
            return False

        mag = Counter(magazine)

        for ch in ransomNote:
            if ch in mag and mag[ch] > 0:
                mag[ch] -= 1
            else:
                return False

        return True
