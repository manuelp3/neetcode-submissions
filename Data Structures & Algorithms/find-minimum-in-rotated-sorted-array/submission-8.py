class Solution:
    def findMin(self, nums: List[int]) -> int:
        low, high = 0, len(nums) - 1
        minimum = nums[0]

        while low <= high:
            if nums[low] < nums[high]:
                minimum = min(minimum, nums[low])
                break
            mid = (low + high) // 2
            minimum = min(minimum, nums[mid])
            if nums[low] > nums[mid]: #first half is not sorted
                high = mid - 1
            else: #second half is not sorted
                low = mid + 1
        return minimum