import heapq

# ALGORITHM DESCRIPTION

# Prim's algorithm is used to find a spanning tree with the minimum cost (the minimum spanning tree). 
# Similar to Dijkstra, Prim's is also a greedy algorithm and works on weighted undirected graphs.
# A spanning tree is a tree that contains all the nodes of the graph(connects all the nodes of the graph) with
# the minimum cost
#Prim's algorithm does not work on disconnected graphs is because there is no way to create a spanning tree with a disconnected graph. 
# Even if there are two components within a disconnected graph, we can only find the spanning tree for each individual component.

# TIME COMPLEXITY
# Prim's algorithm has a time complexity of O(ElogE) that can be mathematically reduce to O(ElogV),
# since E<=V^2

# SPACE COMPLEXITY
# O(E) since our hashset grows linearly to the number of edges our graph has.


def minimumSpanningTree(edges,n):
    # allocate the graph represented as an adj list
    adj = {}
    for i in range(1,n+1):
        adj[i] = []
    
    # initialise the undirect graph as an adj list
    for n1,n2,w in edges:
        adj[n1].append([n2,w])
        adj[n2].append([n1,w])
    
    # initialise the minHeap by choosing an arbitrary node since the MST must contain all nodes
    minHeap = []
    for d,w in adj[1]:
        heapq.heappush(minHeap,[w,1,d])
    
    # allocate the visit set 
    vist = set()
    # add to the vist the chosen node
    vist.add(1)
    # allocate the MST
    mst = []

    # iterate until:
    # or the minHeap is empty
    # or the number of edges in the mst==n-1 (because the mst will alway contain n-1 edges)
    # or we have visited all the nodes (all the nodes are in the mst)
    while len(vist)<n:
        # retrive greedly the current edge with min cost
        w1,n1,n2 = heapq.heappop(minHeap)

        # if already visited the destination this means that a shortes path has been already found
        if n2 in vist:
            continue

        # add the edge to the spanning tree
        mst.append([n1,n2])
        # set the destination as visited
        vist.add(n2)

        # explore the neighboars of n2
        for d,w in adj[n2]:
            if d not in vist:
                heapq.heappush(minHeap,[w,n2,d])
    
    print(mst)
    return


# test 1
minimumSpanningTree([[1,2,10],[1,3,3],[2,3,4],[2,4,1],[3,4,4],[3,5,4],[4,5,2]],5)


   