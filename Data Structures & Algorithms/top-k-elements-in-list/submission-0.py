import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        x = collections.Counter(nums)

        heap = [(-val, key) for key, val in x.items()]
        heapq.heapify(heap)

        res = []
        for i in range(k):
            z = heapq.heappop(heap)
            res.append(z[1])
        return res