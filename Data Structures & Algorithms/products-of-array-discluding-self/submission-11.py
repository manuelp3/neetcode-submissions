class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1] * len(nums)
        product = 1
        for i in range(len(nums) - 1):
            product *= nums[i]
            prefix[i + 1] = product
        postfix = [1] * len(nums)
        product = 1
        res = [1] * len(nums)
        for i in range(len(nums) - 1, -1, -1):
            product *= nums[i]
            postfix[i - 1] = product
            res[i] *= prefix[i] * postfix[i]
        # res = [1] * len(nums)
        # for i in range(len(nums)):
        #     res[i] *= prefix[i] * postfix[i]
        return res