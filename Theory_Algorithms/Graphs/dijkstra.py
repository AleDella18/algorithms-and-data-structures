import heapq

# ALGORITHM DESCRIPTION

# Dijkstra's algorhim computes the shortes path
# from a sorce node to all other nodes in a weighted graph, where all the
# weights are positive, otherwise the algorithm doesn,t work. 
# If there can be also negative weights, it must be used the Bellman-Ford Algorithm
# Its very important to notice that Dijkstra algorithm is a greedy algorithm
# (A greedy algorithm makes the optimal choice at each step, meaning it selects the best option available at each step. 
# In this case, the smallest weight.)

# TIME COMPLEXITY
# 0(ElogE) that can be also approximated to O(ElogV)


def dijkstra(edges,n,src):

    # allocate the graph (represented as an adj list)
    adj = {}
    for i in range(1,n+1):
        adj[i] = []

    # populate the graph (represented as an adj list)
    for s,d,w in edges:
        adj[s].append([d,w])
    
    # allocate the hash map that will contain the shortest path between 
    # the source node and every other node in the graph
    shortest = {}

    # initialise the min heap that, in a greedy way allows us to always retrive
    # first all shortest paths
    minHeap = [[0,src]]

    # iterate until the minHeap is empty
    while minHeap:

        w1, d1 = heapq.heappop(minHeap)
        
        # checks if already found the shortest path to d
        if d1 in shortest:
            continue

        # save the shortest path to d (the greedy approach it is guaranteed by the 
        # use of the minHeap)
        shortest[d1] = w1

        # explore its neighboars
        for d2, w2 in adj[d1]:
            if d2 not in shortest:
                heapq.heappush(minHeap,[w2+w1,d2])
    

    print(shortest)
    return


# test 1
dijkstra([[1,2,10],[1,3,3],[3,2,4],[3,4,8],[3,5,2],[2,4,2],[4,5,5]],5,1)