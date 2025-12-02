from collections import deque

def surroundedRegions(board):
    q = deque()
    directions = [(0,-1),(0,1),(-1,0),(1,0)]

    for row in range(len(board)):
        for col in range(len(board[0])):
            if ((not row or not col or row+1==len(board) or col+1==len(board[0])) and
                 board[row][col]=="O"):
                
                q.append((row,col))
                board[row][col]="T"
                while q:
                    r,c = q.popleft()

                    for dr,dc in directions:
                        if (r+dr in range(len(board)) and
                            c+dc in range(len(board[0])) and
                            board[r+dr][c+dc]=="O"):

                            board[r+dr][c+dc]="T"
                            q.append((r+dr,c+dc))
    
    for row in range(len(board)):
        for col in range(len(board[0])):
            if board[row][col]=="T":
                board[row][col] = "O"
            
            elif board[row][col] == "O":
                board[row][col] = "X"
    
    print(board)
    return


# test 1
surroundedRegions([
  ["X","X","X","X"],
  ["X","O","O","X"],
  ["X","O","O","X"],
  ["X","X","X","O"]])

# test 2
surroundedRegions([["O","X","X","O","X"],
                   ["X","O","O","X","O"],
                   ["X","O","X","O","X"],
                   ["O","X","O","O","O"],
                   ["X","X","O","X","O"]])


# test 3
surroundedRegions([["O","X","O"],
                   ["X","O","X"],
                   ["O","X","O"]])