class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        mcount = 0
        c = 0
        for r in range(len(nums)):
            if nums[r] == 1:
                c +=1
            else:
                mcount = max(mcount,c)
                c = 0
    
        mcount = max(mcount,c)

        return mcount