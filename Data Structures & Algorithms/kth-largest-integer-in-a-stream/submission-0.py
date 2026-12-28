
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.Heap = []
        for num in nums:
            heapq.heappush(self.Heap, num)
        while len(self.Heap) > self.k:
            heapq.heappop(self.Heap)
        

    def add(self, val: int) -> int:
        heapq.heappush(self.Heap,val)
        if len(self.Heap) > self.k:
            heapq.heappop(self.Heap)

        return self.Heap[0]
        
