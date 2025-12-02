import heapq

class UnionFind:
    def __init__(self,n):
        # initialy each node is parent of itself (represent a disjoint set)
        self.par = {node:node for node in range(1,n+1)}
        # initialy the rank (the height of each connect component is 0)
        self.rank = {node:0 for node in range(1,n+1)}
    
    # find the root parent of a node (hence find the connected component to which a node belong)
    def find(self,n):
        # retrive the parent of a node
        p = self.par[n]
        while p != self.par[p]:
            # perfome path compression in order to have inverse hackerman time complexity
            self.par[p] = self.par[self.par[p]]
            p = self.par[p]
        
        return p
    
    def union(self,n1,n2):
        # retrive the root parent of both nodes
        p1,p2 = self.find(n1), self.find(n2)

        # checks if there is a cycle
        if p1==p2:
            return False
        
        if self.rank[p1]>self.rank[p2]:
            self.par[p2] = p1
        
        elif self.rank[p1]<self.rank[p2]:
            self.par[p1] = p2
        
        else:
            self.par[p2] = p1
            self.rank[p1] += 1
        
        return True
    

def minimumSpanningTree(edges,n):
    # allocate a minHeap
    minHeap = []

    # push into the minHeap all the edges (organised by w)
    # hence kind sort all the edges, based on weight, in increasing order
    for s,d,w in edges:
        heapq.heappush(minHeap, [w,s,d])
    
    # initialise unionFind data structure
    sets = UnionFind(n)
    # allocate the minimum spanning tree
    mst = []

    while len(mst) < n-1:
        w,n1,n2 = heapq.heappop(minHeap)

        # checks if there is a cycle
        if not sets.union(n1,n2):
            continue
        
        # if there isn't a cycle the greedy strategy ensures that the curr edge is part of the
        # spanning tree
        mst.append([n1,n2])
    
    print(mst)
    return



# test 1
minimumSpanningTree([[1,2,10],[1,3,3],[2,3,4],[2,4,1],[3,4,4],[3,5,4],[4,5,2]],5)