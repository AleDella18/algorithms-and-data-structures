from collections import deque

def maxAreaOfIsland(grid):
    res = 0

    q = deque()
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col]:
                grid[row][col] = 0
                q.append((row,col))
                count = 0

                while q:
                    count+=1
                    pair=q.popleft()
                    r = pair[0]
                    c = pair[1]

                    if c>0 and grid[r][c-1]:
                        grid[r][c-1]=0
                        q.append((r,c-1))
                    
                    if c+1<len(grid[0]) and grid[r][c+1]:
                        grid[r][c+1]=0
                        q.append((r,c+1))
                    
                    if r>0 and grid[r-1][c]:
                        grid[r-1][c]=0
                        q.append((r-1,c))
                    
                    if r+1<len(grid) and grid[r+1][c]:
                        grid[r+1][c]=0
                        q.append((r+1,c))
                    
                res=max(res,count)
    
    print(res)
    return


# test 1
maxAreaOfIsland([
  [0,1,1,0,1],
  [1,0,1,0,1],
  [0,1,1,0,1],
  [0,1,0,0,1]])

