class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        res = [0] * len(arr)
        m = float("-inf")

        for i in range(len(arr)-2,-1,-1):
            m = max(m,arr[i+1])
            res[i] = m
        
        res[-1] = -1
        return res
