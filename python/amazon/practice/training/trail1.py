import heapq

arr=[3,2,4,1,8]
heap=[]
for ele in arr:
    heapq.heappush(heap,ele)
while heap:
    print(heapq.heappop(heap))