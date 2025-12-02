from collections import deque


def findOrder(numCourses, prerequisites):
    graph = {node:[0,[]] for node in range(numCourses)}

    for course, prerequisite in prerequisites:
        graph[prerequisite][1].append(course)
        graph[course][0]+=1
    
    q = deque([node for node in graph if not graph[node][0]])
    res = []

    while q:
        curr = q.popleft()
        res.append(curr)
        for nei in graph[curr][1]:
            graph[nei][0]-=1
            if not graph[nei][0]:
                q.append(nei)
    
    if len(res)==numCourses:
        print(res)
        return
    else:
        print([])
        return

# test 1
findOrder(3,[[1,0]])

# test 2
findOrder(3,[[0,1],[1,2],[2,0]])

        
