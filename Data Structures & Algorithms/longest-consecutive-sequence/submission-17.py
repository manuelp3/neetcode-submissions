class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hash_set = set()
        max_length = 0

        for num in nums:
            hash_set.add(num)

        for num in hash_set:
            if (num - 1) in hash_set:
                continue
            length = 0
            while num in hash_set:
                num += 1
                length += 1
            max_length = max(max_length, length)
        return max_length