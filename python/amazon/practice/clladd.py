import heapq



def kClosest( points: list[list[int]], k: int) -> list[list[int]]:
# Min-heap of (squared_distance, point)
    heap = []
    for x, y in points:
        dist_sq = x * x + y * y
        heapq.heappush(heap, (dist_sq, [x, y]))
        print(heap)

    answer = []
    for _ in range(k):
        _, pt = heapq.heappop(heap)
        answer.append(pt)

    return answer
print(kClosest([[1,3],[-2,2]],1))
    

