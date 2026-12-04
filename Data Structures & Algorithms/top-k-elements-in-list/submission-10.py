class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            if num in count:
                count[num] += 1
            else:
                count[num] = 1
        pq = []
        for num in count:
            heapq.heappush(pq, [-count[num], num])
        res = []
        for i in range(k):
            value = heapq.heappop(pq)
            res.append(value[1])
        return res