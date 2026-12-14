class Solution:
    def rob(self, nums: List[int]) -> int:
        dp = {}

        def fun(index):
            if index >= len(nums):
                return 0
            if index in dp:
                return dp[index]
            #skip current house, go to adjacent (i+1) or rob current house go to (i + 2)
            skip = fun(index+1)
            rob = nums[index] + fun(index+2)
            dp[index] = max(skip, rob)
            return dp[index]
        
        res = fun(0)
        print(dp)
        return res