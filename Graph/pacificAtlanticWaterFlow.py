from collections import deque

def pacificAtlantic(heights):
    res = []
    q = deque()
    directions = [(0,-1),(0,1),(-1,0),(1,0)]

    for row in range(len(heights)):
        for col in range(len(heights[0])):
            atlantic = False
            pacific = False

            q.append((row,col))
            explored = []
            while q:
                r,c = q.popleft()
                if not r or not c:
                    atlantic = True
                if r+1==len(heights) or c+1==len(heights[0]):
                    pacific = True
                if heights[r][c]!= float("inf"):
                    for dr,dc in directions:
                        if (r+dr in range(len(heights)) and
                            c+dc in range(len(heights[0])) and
                            heights[r+dr][c+dc]!= float("inf") and
                            heights[r+dr][c+dc]<=heights[r][c]):

                            q.append((r+dr,c+dc))
                        
                    explored.append((r,c,heights[r][c]))
                    heights[r][c] = float("inf")        

            
            if pacific and atlantic:
                res.append((row,col))
            for r,c,value in explored:
                heights[r][c] = value

    
    print(res)
    return


# test 1
pacificAtlantic([
  [4,2,7,3,4],
  [7,4,6,4,7],
  [6,3,5,3,6]])

# test 2
pacificAtlantic([[1],[1]])

