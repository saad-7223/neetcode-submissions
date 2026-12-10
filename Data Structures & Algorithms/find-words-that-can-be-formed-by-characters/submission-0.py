from collections import Counter
class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        available = Counter(chars)
        total_length = 0

        for word in words:
            needed = Counter(word)
            if all(needed[ch] <= available[ch] for ch in needed):
                total_length += len(word)

        return total_length