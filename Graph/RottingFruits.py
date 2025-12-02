from collections import deque

def orangesRotting(grid):
    res = 0
    fresh = 0
    q = deque()

    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col]==1:
                fresh+=1
            elif grid[row][col]==2:
                q.append((row,col))
    
    directions = [(0,-1),(0,1),(-1,0),(1,0)]
    while q and fresh:
        l = len(q)
        
        for i in range(l):
            r,c = q.popleft()

            for dr,dc in directions:
                row,col = r+dr,c+dc
                if (row in range(len(grid)) and
                    col in range(len(grid[0])) and
                    grid[row][col]==1):

                    grid[row][col]=2
                    q.append((row,col))
                    fresh-=1
        res+=1
    
    print(str(res)) if not fresh else print(str(-1))
    return




# test 1
orangesRotting([[1,1,0],[0,1,1],[0,1,2]])

# test 2
orangesRotting([[1,0,1],[0,2,0],[1,0,1]])
                        
