class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        combine = []
        for arr in matrix:
            for num in arr:
                combine.append(num)
        
        low, high = 0, len(combine) - 1
        # print(combine)

        while low <= high:
            mid = (low + high) // 2
            if target > combine[mid]:
                low = mid + 1
            elif target < combine[mid]:
                high = mid - 1
            else:
                return True
        return False