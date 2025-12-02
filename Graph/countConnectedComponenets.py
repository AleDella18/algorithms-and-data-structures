from collections import deque
import copy

def countComponents(n,edges):
    graph = {node:[] for node in range(n)}

    for v1,v2 in edges:
       graph[v1].append(v2)
       graph[v2].append(v1)
    
    q = deque()
    visit = set()
    res = 0
    
    for node in graph:
        q.append((node,None))
        prevvisit = copy.deepcopy(visit)
        while q:
            curr,prev = q.popleft()

            if curr not in visit:
                visit.add(curr)
                for nei in graph[curr]:
                    if nei != prev:
                        if nei not in visit:
                            q.append((nei,curr))
    
        if prevvisit!=visit:
            res+=1
    
    print(res)
    return



# test 1
countComponents(3,[[0,1], [0,2]])

# test 2
countComponents(6,[[0,1], [1,2], [2,3], [4,5]])






     