class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        #top k means use heap
        mapped = [[math.sqrt(x*x + y*y), (x, y)] for x, y in points]
        heapq.heapify(mapped)
        ans = []
        for _ in range(k):
            ans.append(heapq.heappop(mapped)[1])
        return ans