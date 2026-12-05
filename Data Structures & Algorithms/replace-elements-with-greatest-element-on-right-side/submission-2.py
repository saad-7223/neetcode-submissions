class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        m = -1
        for i in range(len(arr) - 1, -1, -1):
            cur = arr[i]
            arr[i] = m
            if cur > m:
                m = cur
        return arr