from collections import deque

def validTree(n,edges):
    graph = {node:[] for node in range(n)}

    for v1,v2 in edges:
        graph[v1].append(v2)
        graph[v2].append(v1)
    
    start = 0
    visit = set()
    q = deque()
    q.append((start,None))

    while q:
        curr,prev = q.popleft()
        visit.add(curr)

        for nei in graph[curr]:
            if nei!= prev:
                if nei in visit:
                    print("False")
                    return
                
                q.append((nei,curr))
    
    if len(visit)==n:
        print("True")
        return      
    
    print("False")
    return


# test 1
validTree(5, [[0, 1], [0, 2], [0, 3], [1, 4]])

# test 2
validTree(5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]])

# test 3
validTree(4, [[0,1],[2,3]])