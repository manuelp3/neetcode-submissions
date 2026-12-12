class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        dp = [i for i in nums]
        maximum = dp[0]
        for i in range(1,len(dp)):
            total = dp[i - 1] + dp[i]
            if total > dp[i]:
                dp[i] = total
            maximum = max(maximum, dp[i])
        return maximum