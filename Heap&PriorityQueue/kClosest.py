import heapq

def kClosest(points,k):
    # allocate min heap
    minheap=[]
    res = []
    for x,y in points:
        d = x**2+y**2
        # add the new element to the minheap
        heapq.heappush(minheap,(d,x,y))
    # retrive the k smallest elements
    for _ in range(k):
        _,x,y = heapq.heappop(minheap)
        res.append((x,y))
    return res


# test1
kClosest([[0,2],[2,2]],1)

# test2
kClosest([[0,2],[2,0],[2,2]],2)