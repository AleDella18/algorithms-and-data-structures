import heapq

def networkDelayTime(times,n,k):
    adj = {node:[] for node in range(1,n+1)}

    for s,d,w in times:
        adj[s].append([d,w])
    
    shortest = {}
    minHeap = [[0,k]]
    res = 0

    while minHeap:
        w1,n1 = heapq.heappop(minHeap)

        if n1 in shortest:
            continue
        
        shortest[n1]= w
        res = w1

        for n2,w2 in adj[n1]:
            if n2 not in shortest:
                heapq.heappush(minHeap,[w1+w2,n2])
    
    for n in range(1,n+1):
        if n not in shortest:
            print(-1)
            return
    
    print(res)
    return


# test 1
networkDelayTime([[1,2,1],[2,3,1],[1,4,4],[3,4,1]], 4, 1)

# test 2
networkDelayTime([[1,2,1],[2,3,1]],3, 2)