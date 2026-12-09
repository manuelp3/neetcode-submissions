class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        #[1,2,3,4,5]
        #[3,4,5,6,7]

        #initial partition: [1,2,3], [3,4] | [4,5,5,6,7]
        #[1,2,3,3,4,4,5,5,6,7]
        A, B = nums1, nums2
        if len(A) > len(B):
            A, B = B, A
        total = len(A) + len(B)
        half = total // 2
        low, high = 0, len(A)
        print(A, B)
        while low <= high:
            mid = (low + high) // 2 #1st iteration: mid = 2 [1,2,3]
            # print(mid)
            index = half - mid #1st iteration: mid = 2  [3,4]
            # print(index)

            Aleft = A[mid - 1] if mid > 0 else float("-inf")#right value of left array A
            Aright = A[mid] if mid < len(A) else float("inf")#left value of right array A

            Bleft = B[index - 1] if index > 0 else float("-inf")#right value of left array B
            Bright = B[index] if index < len(B) else float("inf")#left value of right array B
            print(Aleft, Aright)
            print(Bleft, Bright)
            if Aleft <= Bright and Bleft <= Aright:
                if total % 2 == 1:
                    return min(Aright, Bright)
                else:
                    return (max(Aleft, Bleft) + min(Aright, Bright)) / 2
            elif Aleft > Bright: #A needs to decrease, B needs to increase
                high = mid - 1
            elif Bleft > Aright: #A needs to increase, B needs to decrease
                low = mid + 1