class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        minHeap = []

        for x, y in points:
            dist = x*x + y*y
            heapq.heappush(minHeap, (dist, x, y))
        
        result = []

        for _ in range(k):
            dist, x, y = heapq.heappop(minHeap)
            result.append([x, y])
        
        return result