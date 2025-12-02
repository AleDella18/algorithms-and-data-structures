from collections import deque

def numIsLand(grid):
    res = 0

    q = deque()
    for row in range(len(grid)):
        for col in range(len(grid[0])):

            if grid[row][col]=="1":
                grid[row][col]="0"
                q.append((row,col))

                while q:
                    pair = q.popleft()
                    r = pair[0]
                    c = pair[1]
                    
                    if c>0 and grid[r][c-1]=="1":
                        grid[r][c-1]="0"
                        q.append((r,c-1))

                    if c+1<len(grid[0]) and grid[r][c+1]=="1":
                        grid[r][c+1]="0"
                        q.append((r,c+1))
                    
                    if r>0 and grid[r-1][c]=="1":
                        grid[r-1][c]="0"
                        q.append((r-1,c))
                    
                    if r+1<len(grid) and grid[r+1][c]=="1":
                        grid[r+1][c]="0"
                        q.append((r+1,c))
                
                res +=1
    
    print(res)
    return


# test 1
numIsLand([
    ["0","1","1","1","0"],
    ["0","1","0","1","0"],
    ["1","1","0","0","0"],
    ["0","0","0","0","0"]])

# test 2
numIsLand([
    ["1","1","0","0","1"],
    ["1","1","0","0","1"],
    ["0","0","1","0","0"],
    ["0","0","0","1","1"]])