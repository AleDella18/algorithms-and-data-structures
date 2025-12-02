def countComponents(n,edges):
    parent = {node:node for node in range(n)}
    rank = {node:0 for node in range(n)}

    def find(n):
        p = parent[n]

        while p != parent[p]:
            parent[p] = parent[parent[p]]
            p = parent[p]
        
        return p
    
    def union(n1,n2):
        p1,p2 = find(n1),find(n2)

        if p1==p2:
            return False
        
        if rank[p1]>rank[p2]:
            parent[p2]=p1
        
        elif rank[p2]>rank[p1]:
            parent[p1]=p2
        
        else:
            parent[p2]=p1
            rank[p1]+=1
        
        return True
    

    for n1,n2 in edges:
        union(n1,n2)
    
    count = set()
    for n1,n2 in edges:
        count.add(find(n1))
        count.add(find(n2))
    
    print(n) if not (len(count)) else print(len(count))
    return



# test 1
countComponents(3,[[0,1], [0,2]])

# test 2
countComponents(6,[[0,1], [1,2], [2,3], [4,5]])

# test 3
countComponents(1,[])
