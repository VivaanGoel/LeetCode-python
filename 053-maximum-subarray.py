class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        c = 0 
        ans = nums[0]

        for i in nums:
            if c < 0:
                c = 0
            c += i
            if c > ans:
                ans = c    
        return ans
