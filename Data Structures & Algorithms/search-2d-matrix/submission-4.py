class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # [
        #     [1,2,4,8],
        #     [10,11,12,13],
        #     [14,20,30,40]
        # ]
        n = 0 #current array
        length = len(matrix[0]) #length of all arrays
        low, high = 0, length - 1
        low_num, high_num = matrix[n][low], matrix[n][high]

        if target < low_num:
            return False
        while target > high_num and n < len(matrix) - 1:
            n += 1
            high_num = matrix[n][high]
        if n > len(matrix):
            return False
        
        print(matrix[n])
        
        while low <= high:
            mid = (low + high) // 2
            if target > matrix[n][mid]:
                low = mid + 1
            elif target < matrix[n][mid]:
                high = mid - 1
            else:
                return True
        return False
        