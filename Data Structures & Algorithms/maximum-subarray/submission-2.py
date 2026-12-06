class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        res = nums[0]

        cmax = 0

        for i in nums:
            cmax = max(cmax+i, i)

            res = max(cmax,res)

        return res 