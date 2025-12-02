from collections import deque

def islandsAndTreasures(grid):
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if not grid[row][col]:
                q = deque()
                q.append((row,col,1))

                while q:
                    curr = q.popleft()
                    r = curr[0]
                    c = curr[1]
                    d = curr[2]

                    if c>0 and grid[r][c-1]>d:
                        grid[r][c-1] = d
                        q.append((r,c-1,d+1))
                    
                    if c+1<len(grid[0]) and grid[r][c+1]>d:
                        grid[r][c+1] = d
                        q.append((r,c+1,d+1))
                    
                    if r>0 and grid[r-1][c]>d:
                        grid[r-1][c]= d
                        q.append((r-1,c,d+1))
                    
                    if r+1<len(grid) and grid[r+1][c]>d:
                        grid[r+1][c]=d
                        q.append((r+1,c,d+1))
    
    print(grid)
    return



# test 1
islandsAndTreasures([
  [2147483647,-1,0,2147483647],
  [2147483647,2147483647,2147483647,-1],
  [2147483647,-1,2147483647,-1],
  [0,-1,2147483647,2147483647]])

# test 2
islandsAndTreasures([
  [0,-1],
  [2147483647,2147483647]])