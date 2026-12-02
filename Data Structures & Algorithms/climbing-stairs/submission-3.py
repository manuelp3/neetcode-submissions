class Solution:
    def climbStairs(self, n: int) -> int:
        first = 1
        second = 1
        for i in range(n):
            temp = second
            second += first
            first = temp
        return first