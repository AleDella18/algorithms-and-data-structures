from collections import deque

def canFinish(numCourses, prerequisites):
    q = deque()
    graph = {i:[] for i in range(numCourses)}

    for prerequisit, course in prerequisites:
        graph[course].append(prerequisit)

    
    for node in graph:
        root = node
        q.append(node)

        while q:
            curr = q.popleft()
            for course in graph[curr]:
                if course != root:
                    q.append(course)
                else:
                    print("False")
                    return
    
    print("True")
    return


# test 1
canFinish(2,[[0,1]])

# test 2
canFinish(2,[[0,1],[1,0]])
    

