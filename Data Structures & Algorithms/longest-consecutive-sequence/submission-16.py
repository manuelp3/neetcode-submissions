class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set()
        for i in range(len(nums)):
            num_set.add(nums[i])
        
        max_length = 0
        for num in num_set:
            if num - 1 in num_set:
                continue
            length = 0
            while num in num_set:
                length += 1
                max_length = max(max_length, length)
                num += 1
        return max_length