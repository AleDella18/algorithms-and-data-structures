import heapq
 
 
def minCostToConnectPoints(points):
    minHeap = []
    for i in range(1,len(points)):
        w = abs(points[0][0]-points[i][0])+abs(points[0][1]-points[i][1])
        heapq.heappush(minHeap, [w,i])
    
    visit = set()
    visit.add(0)
    mstCost = 0

    while minHeap:
        w,n1 = heapq.heappop(minHeap)
        if n1 in visit:
            continue

        mstCost+=w
        visit.add(n1)

        for n2 in range(len(points)):
            if n2!=n1 and n2 not in visit:
                w = abs(points[n1][0]-points[n2][0])+abs(points[n1][1]-points[n2][1])
                heapq.heappush(minHeap, [w,n2])
        
    print(mstCost)
    return


# test1
minCostToConnectPoints([[0,0],[2,2],[3,3],[2,4],[4,2]])


