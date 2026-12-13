class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # nums1=[1,2,3,4,| 5]
        # nums2=[3,| 4,5,6]
        A, B = nums1, nums2

        if len(A) > len(B):
            A, B = B, A
        
        total = len(A) + len(B)
        half = total // 2
        low, high = 0, len(A)

        while low <= high:
            mid = (low + high) // 2
            indexB = half - mid

            Aleft = A[mid - 1] if mid > 0 else float("-inf")
            Aright = A[mid] if mid < len(A) else float("inf")
            
            Bleft = B[indexB - 1] if indexB > 0 else float("-inf")
            Bright = B[indexB] if indexB < len(B) else float("inf")

            if Aleft <= Bright and Bleft <= Aright:
                if total % 2 == 1:
                    return min(Aright, Bright)
                else:
                    return (max(Aleft, Bleft) + min(Aright, Bright)) / 2
            elif Aleft > Bright: #A has too many elements
                high = mid - 1
            else: #A has too little elements
                low = mid + 1
        