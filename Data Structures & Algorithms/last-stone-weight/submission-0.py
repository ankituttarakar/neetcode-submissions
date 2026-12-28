class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-s for s in stones]
        heapq.heapify(stones)
        while len(stones) > 1:
            F = heapq.heappop(stones)
            S = heapq.heappop(stones)
            
            if F != S:
                D = F-S
                heapq.heappush(stones, D)
        return -stones[0] if stones else 0
