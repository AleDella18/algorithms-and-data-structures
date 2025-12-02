import heapq
from collections import deque
from collections import Counter


def leastInterval(tasks,n):
    # creates an hashMap that countes the occurencies of each elem in tasks
    count = Counter(tasks)
    # initialize the list that will become a maxheap
    maxheap = [-cnt for cnt in count.values()]
    # create the maxheap (in this case is a minheap with negative values)
    heapq.heapify(maxheap)
    # initialize the queue
    q = deque()
    # initialize the time
    time = 0
    
    while maxheap or q:
        time+=1

        if maxheap:
            ctn = heapq.heappop(maxheap)+1
            if ctn:
                q.append((ctn,time+n))
        
        if q and q[0][1]==time:
            heapq.heappush(maxheap,q.popleft()[0])
    return time


    
#test 1
leastInterval(["A","A","A","B","B"],2)

# test 2
leastInterval(["X","X","Y","Y"],2)

# test 3
leastInterval(["A","A","A","B","C"],3)

        

