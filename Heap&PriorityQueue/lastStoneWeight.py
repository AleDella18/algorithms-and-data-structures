import heapq

def lastStoneWeight(stones):
    # convert the naturals in stones into negatives, in order to use a minHeap
    stones=[-s for s in stones]
    # convert the list in minHeap
    heapq.heapify(stones)
    while len(stones)>1:
        s1 = abs(heapq.heappop(stones))
        s2 = abs(heapq.heappop(stones))
        if s1!=s2:
            value = -abs(s1-s2)
            heapq.heappush(stones,value)
    if stones:
        return -stones[0]
    return 0


# test1
lastStoneWeight([2,3,6,2,4])