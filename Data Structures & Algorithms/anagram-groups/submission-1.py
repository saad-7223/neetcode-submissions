class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = defaultdict(list)

        for word in strs:
            countD = [0] * 26

            for ch in word:
                countD[ord(ch) - ord('a')] += 1
            
            d[tuple(countD)].append(word)

        return list(d.values())   