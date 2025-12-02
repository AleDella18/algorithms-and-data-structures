import heapq

def findCheapestPrice(n,flights,src,dst,k):
    adj = {a:[] for a in range(n)}

    for s,d,w in flights:
        adj[s].append([d,w])
    

    shortest = {}
    minHeap = [[0,src,0]]

    while minHeap:
        w1,n,step = heapq.heappop(minHeap)

        if n==dst:
            print(w1)
            return
        
        if step>k:
            continue

        
        shortest[n]=w1
        step+=1

        for d,w2 in adj[n]:
            if d not in shortest:
                heapq.heappush(minHeap,[w1+w2,d,step])
    
    print(-1)
    return



# test 1
findCheapestPrice(4,[[0,1,200],[1,2,100],[1,3,300],[2,3,100]],0,3,1)

# test 2
findCheapestPrice(3,[[1,0,100],[1,2,200],[0,2,100]],1,2,1)

# test 3
findCheapestPrice(5,[[0,1,5],[1,2,5],[0,3,2],[3,1,2],[1,4,1],[4,2,1]],0,2,2)



