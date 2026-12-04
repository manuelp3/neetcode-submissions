class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            if num in count:
                count[num] += 1
            else:
                count[num] = 1
        
        freq = [[] for i in range(len(nums) + 1)]
        #[1] [2] [3] [] [] []
        for num, times in count.items():
            freq[times].append(num)
        
        res = []
        # print(count)
        # print(freq)
        for i in range(len(nums), 0, -1):
            if not freq[i]:
                continue
            for num in freq[i]:
                res.append(num)
                k -=1
            if k == 0:
                break
        return res