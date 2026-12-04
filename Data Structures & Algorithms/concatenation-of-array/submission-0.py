class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        l = len(nums)
        result = [0] * (2*l)
    
        for i in range(l):
            result[i] = nums[i]
            result[i+l] = nums[i]

        return result
